// ブラウザと Python の通信。このファイルでは画面を変更しない。

export async function requestCommandOutputs(command) {
  const controller = new AbortController();
  const timeout = setTimeout(() => controller.abort(), 10000);

  try {
    const response = await fetch("/api/command", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ command }),
      signal: controller.signal,
    });
    if (!response.ok) throw new Error(`Command request failed: ${response.status}`);
    return await response.json();
  } finally {
    clearTimeout(timeout);
  }
}
