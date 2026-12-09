import { useState } from "react";

function App() {
  const [question, setQuestion] = useState("");
  const [answer, setAnswer] = useState("");
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  const handleAsk = async (e) => {
    e.preventDefault();
    if (!question.trim()) return;

    setLoading(true);
    setError("");
    setAnswer("");

    try {
      const res = await fetch("http://127.0.0.1:8000/ask", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ question }),
      });
      const data = await res.json();
      if (!res.ok) throw new Error(data.detail || "Something went wrong");
      setAnswer(data.answer);
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div style={{ maxWidth: "720px", margin: "40px auto", fontFamily: "sans-serif", padding: "0 16px" }}>
      <h1>Smart Study AI Assistant</h1>
      <p>Ask any Java or CS interview concept:</p>

      <form onSubmit={handleAsk} style={{ display: "flex", gap: "8px", marginBottom: "20px" }}>
        <input
          type="text"
          value={question}
          onChange={(e) => setQuestion(e.target.value)}
          placeholder="e.g., How does HashMap work internally in Java?"
          style={{ flex: 1, padding: "10px", fontSize: "16px" }}
        />
        <button type="submit" disabled={loading} style={{ padding: "10px 20px", fontSize: "16px", cursor: "pointer" }}>
          {loading ? "Thinking..." : "Ask AI"}
        </button>
      </form>

      {error && <p style={{ color: "red" }}>Error: {error}</p>}
      {answer && (
        <div style={{ background: "#f4f6f8", padding: "16px", borderRadius: "8px", whiteSpace: "pre-wrap", lineHeight: "1.6" }}>
          {answer}
        </div>
      )}
    </div>
  );
}

export default App;