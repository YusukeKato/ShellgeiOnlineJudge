"""test専用container内のChromiumで実frontendの提出と表示を検証する。"""

import json
import os
import re
import subprocess
from pathlib import Path

from soj_tools.problem_review import browser_plan
from tests.integration.image_samples import animated_gif_command, write_image_command

# 任意group未導入でも通常の型検査を妨げず、導入時には実際の型情報で検査する。
from playwright.sync_api import Page, expect, sync_playwright  # type: ignore[import-not-found]

VIEWPORT_WIDTHS = (320, 375, 390, 430, 768, 1024, 1440)
CONTACT_FORM_URL = (
    "https://docs.google.com/forms/d/e/"
    "1FAIpQLSe8XIueiVyEXZBlVzwTYzqF241MLRkYK17PCtKy8Y94Fs7z1A/viewform?usp=dialog"
)


def switch_language(page: Page, language: str) -> None:
    """共通headerから表示言語を選び、選択状態・html属性・設定保存を確認する。"""
    button = page.get_by_role("banner").get_by_role(
        "button", name="日本語" if language == "ja" else "English", exact=True
    )
    button.click()
    expect(button).to_have_attribute("aria-pressed", "true")
    expect(page.locator("html")).to_have_attribute("lang", language)
    assert page.evaluate("localStorage.getItem('soj-language')") == language


def assert_page_width(page: Page) -> None:
    """全体の横スクロールが発生せず、headerと本文を現在の画面幅で操作できることを確認する。"""
    assert page.evaluate(
        "document.documentElement.scrollWidth <= window.innerWidth + 1"
    ), f"page overflows at {page.viewport_size}"
    expect(page.get_by_role("banner")).to_be_visible()
    expect(
        page.get_by_role("banner").get_by_role("button", name="English")
    ).to_be_visible()


def capture_result_screenshots(page: Page) -> None:
    """実際の正解結果をPCの日英・スマートフォン日本語で保存し、元の表示へ戻す。"""
    directory = Path("/tmp/soj-ui")
    directory.mkdir(parents=True, exist_ok=True)
    original_viewport = page.viewport_size
    try:
        page.set_viewport_size({"width": 1440, "height": 1000})
        for language in ("ja", "en"):
            switch_language(page, language)
            page.screenshot(
                path=directory / f"desktop-{language}.png",
                full_page=True,
                animations="disabled",
            )
        page.set_viewport_size({"width": 390, "height": 844})
        switch_language(page, "ja")
        page.screenshot(
            path=directory / "mobile-ja.png", full_page=True, animations="disabled"
        )
    finally:
        switch_language(page, "ja")
        if original_viewport is not None:
            page.set_viewport_size(original_viewport)


def check_problem_picker(page: Page, language: str) -> None:
    """狭い画面でも各カテゴリを開け、選択済み問題を変更せず閉じられることを確認する。"""
    problem_id = page.locator("#selected-text").inner_text()
    picker = page.locator("details.problem-picker")
    summary = picker.locator("summary")
    expect(summary).to_contain_text(
        "問題を選ぶ" if language == "ja" else "Choose problem"
    )
    summary.click()
    expect(picker).to_have_attribute("open", "")
    categories = (
        ("通常", "練習", "画像", "正規表現")
        if language == "ja"
        else ("Standard", "Practice", "Image", "Regex")
    )
    for category in categories:
        button = picker.get_by_role("button", name=category, exact=True)
        button.click()
        expect(button).to_have_attribute("aria-pressed", "true")
        expect(picker.locator(".problem-option").first).to_be_visible()
        assert_page_width(page)
    summary.click()
    expect(picker).not_to_have_attribute("open", "")
    expect(page.locator("#selected-text")).to_have_text(problem_id)


def check_responsive_playground(page: Page) -> None:
    """実結果を保持して日英・7画面幅を検証し、長いコードのoverflowを局所に限定する。"""
    input_code = page.locator("#input-text")
    output_code = page.locator("#user-output-text")
    original_input = input_code.text_content()
    original_output = output_code.text_content()
    original_command = page.locator("#cmdline").input_value()
    long_line = "0123456789" * 100
    # 表示だけのfixtureを一時注入し、追加提出や判定データの変更を行わない。
    input_code.evaluate("(node, value) => { node.textContent = value; }", long_line)
    output_code.evaluate("(node, value) => { node.textContent = value; }", long_line)
    page.locator("#cmdline").fill(long_line)
    try:
        for width in VIEWPORT_WIDTHS:
            page.set_viewport_size({"width": width, "height": 900})
            for language in ("ja", "en"):
                switch_language(page, language)
                assert_page_width(page)
                expect(page.locator("#cmdline")).to_have_value(long_line)
                for code in (input_code, output_code):
                    bounds = code.evaluate(
                        """node => {
                            const pre = node.closest('pre');
                            const box = pre.getBoundingClientRect();
                            return {
                                left: box.left, right: box.right,
                                width: window.innerWidth,
                                client: pre.clientWidth, scroll: pre.scrollWidth,
                                overflow: getComputedStyle(pre).overflowX
                            };
                        }"""
                    )
                    assert bounds["left"] >= -1
                    assert bounds["right"] <= bounds["width"] + 1
                    if bounds["scroll"] > bounds["client"] + 1:
                        assert bounds["overflow"] in {"auto", "scroll"}
                check_problem_picker(page, language)
    finally:
        input_code.evaluate(
            "(node, value) => { node.textContent = value; }", original_input
        )
        output_code.evaluate(
            "(node, value) => { node.textContent = value; }", original_output
        )
        page.locator("#cmdline").fill(original_command)


def check_about_page(page: Page) -> None:
    """案内画面も日英・各画面幅で操作でき、問い合わせ先と正本versionを維持することを確認する。"""
    page.get_by_role("banner").get_by_role("link", name="About", exact=True).click()
    for width in VIEWPORT_WIDTHS:
        page.set_viewport_size({"width": width, "height": 900})
        for language in ("ja", "en"):
            switch_language(page, language)
            assert_page_width(page)
            expect(
                page.get_by_role("main").get_by_role("heading", level=1)
            ).to_be_visible()
            expect(
                page.get_by_text(
                    f"version: {os.environ['SOJ_EXPECTED_VERSION']}", exact=True
                )
            ).to_be_visible()
            forms = page.locator(f'a[href="{CONTACT_FORM_URL}"]')
            assert forms.count() > 0
            for form in forms.all():
                expect(form).to_be_visible()
                expect(form).to_have_attribute("target", "_blank")
                expect(form).to_have_attribute("rel", re.compile(r"\bnoopener\b"))
                expect(form).to_have_attribute("rel", re.compile(r"\bnoreferrer\b"))


def submit(page: Page, command: str, verdict: str, label: str) -> int:
    """実ボタンから提出し、HTTP結果・表示・保存IDとボタンの操作可否を確認する。"""
    page.locator("#cmdline").fill(command)
    # 実rate limitの枠を前の提出と共有するため、操作間隔を確保する。
    page.wait_for_timeout(1100)
    with page.expect_response(
        lambda response: "/api/v3/submissions" in response.url
    ) as pending:
        page.locator("#submit-button").click()
    response = pending.value
    assert response.status == 200
    result = response.json()
    assert result["verdict"] == verdict
    assert result["persistence"] == "saved"
    expect(page.locator("#result-text")).to_contain_text(label)
    expect(page.locator("#submit-button")).to_be_enabled()
    return int(result["submission_id"])


def check_regex_problems(page: Page, targets: list[str]) -> list[int]:
    """指定された正規表現問題を日英・大小画面と実提出で確認する。

    通常は代表1問、全件modeではshardに割り当てられた問題を受け取る。画像名と先頭問題だけの
    解答表示検査には全REGEX問題での通し番号を使い、shardをまたいでも重複・欠落させない。
    """
    ids = []
    catalog = page.request.get("https://frontend/api/problems").json()
    regex_ids = sorted(
        item["id"] for item in catalog if item["id"].startswith("REGEX-")
    )
    for problem_id in targets:
        number = regex_ids.index(problem_id) + 1
        page.goto(f"https://frontend/?problem={problem_id}", wait_until="networkidle")
        detail = page.request.get(f"https://frontend/api/problems/{problem_id}").json()
        expect(page.locator("#selected-text")).to_have_text(problem_id)
        expect(page.locator("#input-text")).to_have_text(detail["input"])
        expect(page.locator("#expected-image")).to_have_count(0)
        for width in (320, 1440):
            page.set_viewport_size({"width": width, "height": 1000})
            for language in ("ja", "en"):
                switch_language(page, language)
                picker = page.locator("details.problem-picker")
                picker.locator("summary").click()
                expect(
                    picker.get_by_role(
                        "button",
                        name="正規表現" if language == "ja" else "Regex",
                        exact=True,
                    )
                ).to_have_attribute("aria-pressed", "true")
                expect(picker.locator(".problem-option")).to_have_count(len(regex_ids))
                expect(picker.locator("summary")).to_contain_text(
                    detail[f"title_{language}"]
                )
                expect(picker.locator(".problem-option").first).to_contain_text(
                    "REGEX-00000001"
                )
                if number == 1:
                    expect(page.locator("#problem-text")).to_contain_text(
                        detail["answer"].strip()
                    )
                assert_page_width(page)
                page.screenshot(
                    path=f"/tmp/soj-ui/regex-{number}-{width}-{language}.png",
                    full_page=True,
                )
                picker.locator("summary").click()
        switch_language(page, "ja")
        ids.append(submit(page, detail["answer"], "accepted", "正解"))
        expect(page.locator("#user-output-text")).to_have_text(
            detail["expected_output"]
        )
    return ids


def check_problem(page: Page, problem_id: str) -> int:
    """問題dataを基に選択・日英大小画面を検査し、1回の実提出結果を全表示で照合する。"""
    response = page.request.get(f"https://frontend/api/problems/{problem_id}")
    assert response.status == 200
    detail = response.json()
    page.goto("https://frontend/?problem=STANDARD-00000001", wait_until="networkidle")
    switch_language(page, "ja")
    picker = page.locator("details.problem-picker")
    picker.locator("summary").click()
    category = {
        "STANDARD": "通常",
        "PRACTICE": "練習",
        "IMAGE": "画像",
        "REGEX": "正規表現",
    }[problem_id.split("-", 1)[0]]
    picker.get_by_role("button", name=category, exact=True).click()
    picker.get_by_role("button", name=re.compile(re.escape(problem_id))).click()
    expect(page).to_have_url(re.compile(rf"\?problem={re.escape(problem_id)}$"))
    image_problem = problem_id.startswith("IMAGE-")
    command = "textimg SOJ -o media/output.jpg" if image_problem else detail["answer"]
    submission_id = 0
    actual_stdout = ""
    for phase in ("before", "submitted"):
        if phase == "submitted":
            switch_language(page, "ja")
            with page.expect_response(
                lambda result: "/api/v3/submissions" in result.url
            ) as pending:
                submission_id = submit(
                    page,
                    command,
                    "wrong_image" if image_problem else "accepted",
                    "不正解" if image_problem else "正解",
                )
            execution = pending.value.json()["execution"]
            actual_stdout = execution["stdout"] + execution["stderr"]
        for width in (320, 1440):
            page.set_viewport_size({"width": width, "height": 1000})
            for language in ("ja", "en"):
                switch_language(page, language)
                expect(page.locator("#problem-heading")).to_have_text(
                    detail[f"title_{language}"]
                )
                assert (
                    page.locator("#problem-text").text_content()
                    == detail[f"statement_{language}"]
                )
                assert page.locator("#input-text").text_content() == (
                    detail["input"] or "NULL"
                )
                if image_problem:
                    expect(page.locator(".problem-panel")).to_contain_text(
                        "ImageMagick"
                    )
                    expect(page.locator("#expected-image")).to_be_visible()
                else:
                    expect(page.locator("#expected-image")).to_have_count(0)
                    assert page.locator("#output-text").text_content() == (
                        detail["expected_output"] or "NULL"
                    )
                if phase == "submitted":
                    expect(page.locator("#result-text")).to_have_text(
                        (
                            ("不正解" if language == "ja" else "Wrong answer")
                            if image_problem
                            else ("正解" if language == "ja" else "Accepted")
                        )
                    )
                    expect(page.locator("#cmdline")).to_have_value(command)
                    if image_problem:
                        expect(page.locator("#result-image")).to_be_visible()
                    else:
                        assert page.locator("#user-output-text").text_content() == (
                            actual_stdout
                        )
                assert_page_width(page)
                page.screenshot(
                    path=f"/tmp/soj-ui/problem-{problem_id}-{phase}-{width}-{language}.png",
                    full_page=True,
                    animations="disabled",
                )
    return submission_id


def main() -> None:
    """実imageのzlib修正下限と、外部通信・mockなしの画面・提出・保存を検証する。"""
    # 同じPython baseの別copyも、upstream文字列ではなく実収録Debian revisionを検査する。
    installed_zlib = subprocess.check_output(
        ["dpkg-query", "-W", "-f=${Version}", "zlib1g"], text=True
    ).strip()
    subprocess.run(
        [
            "dpkg",
            "--compare-versions",
            installed_zlib,
            "ge",
            "1:1.3.dfsg+really1.3.1-1+deb13u1",
        ],
        check=True,
    )
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch()
        # 一時自己署名証明書のみ例外扱い。ホスト側HTTP testはCA検証も実施する。
        page = browser.new_page(ignore_https_errors=True)
        page.set_default_timeout(45000)
        errors: list[str] = []
        page.on("pageerror", lambda error: errors.append(str(error)))
        page.goto("https://frontend/", wait_until="networkidle")
        submissions: list[str] = []
        page.on(
            "request",
            lambda request: (
                submissions.append(request.url)
                if request.method == "POST" and "/api/v3/submissions" in request.url
                else None
            ),
        )
        expect(page.locator("html")).to_have_attribute("lang", "ja")
        expect(page.locator("#result-image")).to_have_count(0)
        expect(page.locator("#expected-image")).to_have_count(0)
        ids = [submit(page, "echo test", "accepted", "正解")]
        expect(page.locator("#user-output-text")).to_contain_text("test")
        capture_result_screenshots(page)
        # 表示切替だけで入力・結果・対象問題が変わらず、再提出も発生しないことを確認する。
        selected = page.locator("#selected-text").inner_text()
        page.locator("#cmdline").fill("printf '次の入力'")
        for language, label in (("en", "Accepted"), ("ja", "正解"), ("en", "Accepted")):
            switch_language(page, language)
            expect(page.locator("#cmdline")).to_have_value("printf '次の入力'")
            expect(page.locator("#selected-text")).to_have_text(selected)
            expect(page.locator("#result-text")).to_have_text(label)
            expect(page.locator("#user-output-text")).to_contain_text("test")
            expect(page.locator("#shellgei-text")).to_contain_text("echo test")
        assert len(submissions) == 1
        page.reload(wait_until="networkidle")
        expect(page.locator("html")).to_have_attribute("lang", "en")
        expect(page.locator("#result-text")).to_have_text("Not run yet")
        switch_language(page, "ja")
        # 既知のアニメーションを実提出し、ブラウザでのフレーム切替を確認する。
        gif_command = animated_gif_command()
        ids.append(submit(page, gif_command, "wrong_answer", "不正解"))
        gif_image = page.locator("#result-image")
        expect(gif_image).to_have_attribute(
            "src", re.compile(r"^data:image/gif;base64,")
        )
        page.wait_for_function(
            "document.querySelector('#result-image').naturalWidth > 0"
        )
        frames = set()
        for _ in range(5):
            frames.add(gif_image.screenshot(animations="allow"))
            page.wait_for_timeout(130)
        assert len(frames) > 1, "GIF must animate in the browser"
        ids.append(submit(page, "printf wrong", "wrong_answer", "不正解"))
        ids.append(
            submit(
                page,
                "sleep 20",
                "execution_failure",
                "Execution failed: Execution timed out",
            )
        )
        ids.append(
            submit(
                page,
                "seq 1 2000",
                "execution_failure",
                "Execution failed: Output limit exceeded",
            )
        )
        page.locator("details.problem-picker summary").click()
        page.get_by_role("button", name="画像", exact=True).click()
        page.get_by_role("button", name=re.compile("IMAGE-00000001")).click()
        expect(page.locator("#selected-text")).to_have_text("IMAGE-00000001")
        expect(page.locator("#expected-image")).to_be_visible()
        detail = page.request.get("https://frontend/api/problems/IMAGE-00000001").json()
        jpeg = page.request.get("https://frontend" + detail["image"])
        assert jpeg.ok
        jpeg_command = write_image_command(jpeg.body(), "jpg")
        ids.append(submit(page, jpeg_command, "accepted", "正解"))
        expect(page.locator("img#result-image")).to_be_visible()
        page.wait_for_function(
            """() => {
                const image = document.querySelector('img#result-image');
                return image && image.complete && image.naturalWidth > 0;
            }"""
        )
        # 判定JPEGと表示GIFが両方存在しても画像問題を正解と判定し、表示にはGIFを選ぶ。
        both = jpeg_command + "\n" + gif_command
        ids.append(submit(page, both, "accepted", "正解"))
        expect(page.locator("#result-image")).to_have_attribute(
            "src", re.compile(r"^data:image/gif;base64,")
        )
        check_responsive_playground(page)
        check_about_page(page)
        catalog = page.request.get("https://frontend/api/problems").json()
        # 全件modeではCI jobごとのshardだけを開く。共通UIの検査は各shardで実施する。
        regex_ids, review_ids = browser_plan(
            [item["id"] for item in catalog],
            os.environ.get("SOJ_BROWSER_PROBLEM_IDS", "all"),
            os.environ.get("SOJ_BROWSER_SHARD", "0/1"),
        )
        ids.extend(check_regex_problems(page, regex_ids))
        # 共通UIの7提出と正規表現の対象を維持し、追加問題数を固定値へ書き込まない。
        common_count = 7 + len(regex_ids)
        assert len(ids) == common_count
        ids.extend(check_problem(page, pid) for pid in review_ids)
        assert len(submissions) == common_count + len(review_ids)
        assert not errors
        browser.close()
        print(json.dumps({"submission_ids": ids}))


if __name__ == "__main__":
    main()
