
import { useEffect, useRef, useState } from "react";
import "./index.css";

const API_URL = `${import.meta.env.VITE_API_URL}/api/v1/chat`;

const suggestions = [
  "How long does debit card delivery take?",
  "What should I do if my card is lost?",
  "How can I report an unauthorized transaction?",
  "How do I keep my account secure?",
];

function App() {
  const [messages, setMessages] = useState([]);
  const [question, setQuestion] = useState("");
  const [loading, setLoading] = useState(false);
  const messagesEndRef = useRef(null);

  useEffect(() => {
    messagesEndRef.current?.scrollIntoView({ behavior: "smooth" });
  }, [messages, loading]);

  async function sendMessage(text = question) {
    const trimmedQuestion = text.trim();

    if (!trimmedQuestion || loading) return;

    setMessages((previous) => [
      ...previous,
      { role: "user", content: trimmedQuestion },
    ]);

    setQuestion("");
    setLoading(true);

    try {
      const response = await fetch(API_URL, {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({ question: trimmedQuestion }),
      });

      if (!response.ok) {
        const errorData = await response.json().catch(() => ({}));
        throw new Error(
          errorData.detail || "Unable to get a response. Please try again."
        );
      }

      const data = await response.json();

      setMessages((previous) => [
        ...previous,
        { role: "assistant", content: data.answer },
      ]);
    } catch (error) {
      setMessages((previous) => [
        ...previous,
        {
          role: "assistant",
          content: `Sorry, something went wrong: ${error.message}`,
          error: true,
        },
      ]);
    } finally {
      setLoading(false);
    }
  }

  function handleSubmit(event) {
    event.preventDefault();
    sendMessage();
  }

  function newChat() {
    if (loading) return;
    setMessages([]);
    setQuestion("");
  }

  return (
    <div className="app-layout">
      <aside className="sidebar">
        <div className="brand">
          <div className="brand-icon">D</div>
          <div>
            <h2>DemoBank</h2>
            <span>AI SUPPORT</span>
          </div>
        </div>

        <button className="new-chat-button" onClick={newChat}>
          <span>＋</span> New conversation
        </button>

        <div className="sidebar-section">
          <p className="sidebar-label">YOUR ASSISTANT</p>
          <div className="assistant-status">
            <span className="status-dot" />
            <div>
              <strong>Support Assistant</strong>
              <small>Available to help</small>
            </div>
          </div>
        </div>

        <div className="sidebar-footer">
          <div className="security-icon">♧</div>
          <div>
            <strong>Secure conversations</strong>
            <small>Your support experience matters.</small>
          </div>
        </div>
      </aside>

      <main className="main-panel">
        <header className="topbar">
          <div>
            <span className="mobile-brand">DemoBank</span>
            <h3>Customer Support</h3>
          </div>
          <div className="online-status">
            <span className="status-dot" /> AI assistant online
          </div>
        </header>

        <section className="chat-area">
          {messages.length === 0 ? (
            <div className="welcome-screen">
              <div className="welcome-icon">✦</div>
              <p className="eyebrow">DEMO BANK · AI SUPPORT</p>
              <h1>How can we help<br />you today?</h1>
              <p className="welcome-description">
                Ask a question about your DemoBank account, debit card,
                security, or banking policies.
              </p>

              <div className="suggestion-grid">
                {suggestions.map((suggestion) => (
                  <button
                    key={suggestion}
                    className="suggestion-card"
                    onClick={() => sendMessage(suggestion)}
                    disabled={loading}
                  >
                    <span>{suggestion}</span>
                    <span className="suggestion-arrow">↗</span>
                  </button>
                ))}
              </div>
            </div>
          ) : (
            <div className="messages">
              {messages.map((message, index) => (
                <div
                  key={index}
                  className={`message-row ${message.role}`}
                >
                  <div className="message-avatar">
                    {message.role === "assistant" ? "D" : "Y"}
                  </div>
                  <div className="message-content">
                    <span className="message-name">
                      {message.role === "assistant"
                        ? "DemoBank Assistant"
                        : "You"}
                    </span>
                    <div
                      className={`message-bubble ${
                        message.error ? "error-bubble" : ""
                      }`}
                    >
                      {message.content}
                    </div>
                  </div>
                </div>
              ))}

              {loading && (
                <div className="message-row assistant">
                  <div className="message-avatar">D</div>
                  <div className="message-content">
                    <span className="message-name">DemoBank Assistant</span>
                    <div className="message-bubble typing">
                      <span />
                      <span />
                      <span />
                    </div>
                  </div>
                </div>
              )}

              <div ref={messagesEndRef} />
            </div>
          )}
        </section>

        <footer className="input-area">
          <form className="chat-form" onSubmit={handleSubmit}>
            <input
              value={question}
              onChange={(event) => setQuestion(event.target.value)}
              placeholder="Ask anything about DemoBank..."
              disabled={loading}
              maxLength={2000}
            />
            <button
              type="submit"
              disabled={loading || !question.trim()}
              aria-label="Send message"
            >
              ↑
            </button>
          </form>
          <p className="disclaimer">
            AI-generated responses may contain errors. Verify important
            information with DemoBank support.
          </p>
        </footer>
      </main>
    </div>
  );
}

export default App;
