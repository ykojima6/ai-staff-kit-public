(() => {
  const byId = id => document.getElementById(id);
  const launch = byId("launch");
  const feedback = byId("feedback");
  let prompt;
  function select() {
    const claude = document.querySelector('input[name="client"]:checked').value === "claude";
    byId("claude-note").hidden = !claude;
    byId("codex-note").hidden = claude;
    byId("client-name").textContent = claude ? "ClaudeデスクトップのCode画面" : "Codex";
    if (prompt) {
      launch.href = (claude ? "claude://code/new?q=" : "codex://new?prompt=") + encodeURIComponent(prompt);
      launch.hidden = false;
      feedback.textContent = "";
    }
  }
  document.querySelectorAll('input[name="client"]').forEach(el => el.addEventListener("change", select));
  async function load(kind, status) {
    try {
      const res = await fetch(kind + "-prompt.txt", {cache: "no-store"});
      if (!res.ok) throw new Error();
      const text = await res.text();
      if (!text.startsWith("このMacで") || !text.includes("\nPY\n")) throw new Error();
      if (kind === "install") {
        prompt = text;
        select();
      }
      const copy = byId("copy-" + kind);
      copy.disabled = false;
      copy.addEventListener("click", async () => {
        try {
          await navigator.clipboard.writeText(text);
          status.textContent = "コピーしました。新しい会話に貼ってください。";
        } catch {
          status.textContent = "「依頼文を読む」を開き、全文を選んでコピーしてください。";
        }
      });
    } catch {
      status.textContent = "依頼文を読み込めませんでした。ページを再読み込みしてください。";
    }
  }
  select();
  load("install", feedback);
  load("remove", byId("remove-feedback"));
})();
