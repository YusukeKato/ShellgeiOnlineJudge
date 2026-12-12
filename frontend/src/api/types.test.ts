import { expect, test } from "vitest";
import fixture from "./submission.fixture.json";
import { ApiContractError, parsePublicApiError, parseSubmissionResponse } from "./types";

test("公開モデルとの共通サンプルは成功・エラーとも全項目を保持する", () => {
  expect(parseSubmissionResponse(fixture.response)).toStrictEqual(fixture.response);
  expect(parsePublicApiError(fixture.error)).toStrictEqual(fixture.error);
});

test("保存結果とIDが矛盾する応答や未知の実行状態を受け付けない", () => {
  const { response } = fixture;
  expect(() => parseSubmissionResponse({ ...response, submission_id: null })).toThrow(
    ApiContractError,
  );
  const execution = { ...response.execution, status: "unknown" };
  expect(() => parseSubmissionResponse({ ...response, execution })).toThrow(ApiContractError);
});
