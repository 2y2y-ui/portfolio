// localStorage の読み書き。プライベートモードなどで使えない環境では例外が出るため、
// 読めなければ null、書けなければ記録しないで続行する（演出や言語の記録は必須ではない）。

export function readStorage(key) {
  try {
    return window.localStorage.getItem(key);
  } catch {
    return null;
  }
}

export function writeStorage(key, value) {
  try {
    window.localStorage.setItem(key, value);
  } catch {
    // 保存できなくても表示には影響しない
  }
}
