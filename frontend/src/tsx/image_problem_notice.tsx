import { useLanguage } from "../language";

export default function ImageProblemNotice() {
  // 利用上の注意と画像問題の本文で、同じ制限を選択中の言語で案内する。
  const { text } = useLanguage();
  return (
    <p className="muted">
      {text(
        "現在、提出環境ではImageMagickを利用できません。画像問題は引き続き閲覧・提出できますが、convertを使う回答例は実行できず、問題を解けない場合があります。",
        "ImageMagick is currently unavailable in the submission environment. You can still view image problems and submit answers, but examples that use convert cannot run, so some image problems may be impossible to solve here.",
      )}
    </p>
  );
}
