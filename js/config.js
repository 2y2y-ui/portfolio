// 演出のタイミング（ミリ秒）。見え方の調整はここだけで行う。

export const config = {
  initialDelayMs: 500, // 打ち始める前の間
  charDelayMs: 70, // 1文字あたりの間隔
  charJitterMs: 30, // 1文字ごとの間隔のゆらぎ（±）
  preEnterDelayMs: 250, // Enter を押す前の間
  lineDelayMs: 40, // 出力1行あたりの間隔
  betweenCommandsMs: 500, // 次のコマンドまでの間
  handoffDelayMs: 300, // 入力欄を有効にするまでの間
  maxTotalMs: 4000, // 受け入れ基準の確認用（ゆらぎ最大でもこれ以内）
};
