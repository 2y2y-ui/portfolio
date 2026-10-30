// 1文字ずつ入力する処理（汎用）。AbortSignal を渡すと、待機中のタイマーごと中止できる。
// 中止されると signal.reason で reject するので、呼び出し側で signal.aborted を見て扱う。

export function sleep(ms, signal) {
  return new Promise((resolve, reject) => {
    if (signal?.aborted) {
      reject(signal.reason);
      return;
    }
    const onAbort = () => {
      clearTimeout(timer);
      reject(signal.reason);
    };
    const timer = setTimeout(() => {
      signal?.removeEventListener("abort", onAbort);
      resolve();
    }, ms);
    signal?.addEventListener("abort", onAbort, { once: true });
  });
}

// -jitterMs 〜 +jitterMs の整数
function randomJitter(jitterMs) {
  return Math.round((Math.random() * 2 - 1) * jitterMs);
}

export async function typeText(text, { onChar, charDelayMs, jitterMs = 0, signal }) {
  for (const char of text) {
    await sleep(Math.max(0, charDelayMs + randomJitter(jitterMs)), signal);
    onChar(char);
  }
}
