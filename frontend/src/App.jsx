import { useEffect, useRef, useState } from "react";
import ReactMarkdown from "react-markdown";
import remarkGfm from "remark-gfm";
import "./index.css";

const API_URL = `${import.meta.env.VITE_API_URL ?? ""}/api/v1/chat`;
const STORAGE_KEY = "demobank-chats";
const CARD_PATTERN = /(?:\d[ -]?){13,19}/;

const topics = [
  ["Card delivery", "How long does debit card delivery take?"],
  ["Lost card", "What should I do if my card is lost?"],
  ["Unknown payment", "How can I report an unauthorized transaction?"],
  ["Account safety", "How do I keep my account secure?"],
];

function loadChats() {
  try {
    return JSON.parse(sessionStorage.getItem(STORAGE_KEY)) || [];
  } catch {
    return [];
  }
}

const shorten = (text, length) =>
  text.length > length ? `${text.slice(0, length).trim()}…` : text;

// Plain text for sidebar previews: drops headings and Markdown symbols
const plain = (markdown) =>
  markdown
    .replace(/^\s*#{1,6}\s.*$/gm, "") // headings repeat the question
    .replace(/\[([^\]]+)\]\([^)]+\)/g, "$1") // links keep their text
    .replace(/^\s*([-*+>]|\d+\.)\s+/gm, "") // list and quote markers
    .replace(/\*\*|__|`|\|/g, "")
    .replace(/\s+/g, " ")
    .trim();

// Messages that should type out once (not saved, so a refresh won't replay them)
const fresh = new WeakSet();

function Answer({ message, onGrow }) {
  const parts = message.content.split(/(\s+)/);
  const [count, setCount] = useState(fresh.has(message) ? 0 : parts.length);
  const done = count >= parts.length;

  useEffect(() => {
    if (done) {
      fresh.delete(message);
      return;
    }
    const timer = setTimeout(() => setCount((c) => c + 2), 40); // one word + its space
    return () => clearTimeout(timer);
  }, [count, done, message]);

  useEffect(() => {
    onGrow(); // braces matter: an effect must not return this value
  }, [count]);

  return (
    <div className="markdown">
      <ReactMarkdown remarkPlugins={[remarkGfm]}>
        {parts.slice(0, count).join("")}
      </ReactMarkdown>
    </div>
  );
}

export default function App() {
  const [chats, setChats] = useState(loadChats);
  const [activeId, setActiveId] = useState(null); // null = new, empty chat
  const [pendingId, setPendingId] = useState(null);
  const [question, setQuestion] = useState("");
  const [menuOpen, setMenuOpen] = useState(false);
  const controllerRef = useRef(null);
  const endRef = useRef(null);

  const messages = chats.find((chat) => chat.id === activeId)?.messages ?? [];
  const loading = pendingId !== null;
  const hasCard = CARD_PATTERN.test(question);

  useEffect(() => {
    try {
      sessionStorage.setItem(STORAGE_KEY, JSON.stringify(chats));
    } catch {
      // The app still works without storage
    }
  }, [chats]);

  useEffect(() => {
    endRef.current?.scrollIntoView({ block: "end" });
  }, [messages.length, activeId, loading]);

  function addMessage(id, message) {
    setChats((all) =>
      all.map((chat) =>
        chat.id === id ? { ...chat, messages: [...chat.messages, message] } : chat
      )
    );
  }

  async function send(text = question) {
    const content = text.trim();
    if (!content || loading || CARD_PATTERN.test(content)) return;

    const id = activeId ?? Date.now();
    const userMessage = { role: "user", content };
    if (activeId === null) {
      setChats((all) => [{ id, messages: [userMessage] }, ...all]);
      setActiveId(id);
    } else {
      addMessage(id, userMessage);
    }
    setQuestion("");
    setPendingId(id);

    const controller = new AbortController();
    controllerRef.current = controller;
    const timer = setTimeout(() => controller.abort(), 60000);
    try {
      const response = await fetch(API_URL, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ question: content }),
        signal: controller.signal,
      });
      const data = await response.json().catch(() => ({}));
      if (!response.ok || !data.answer) throw new Error("Bad response");
      const reply = { role: "assistant", content: data.answer };
      fresh.add(reply);
      addMessage(id, reply);
    } catch {
      addMessage(id, {
        role: "assistant",
        error: true,
        content: controller.signal.aborted
          ? "Response stopped. Send your question again when you're ready."
          : "We couldn't get an answer. Check your connection and send it again.",
      });
    } finally {
      clearTimeout(timer);
      setPendingId(null);
    }
  }

  function openChat(id) {
    setActiveId(id);
    setQuestion("");
    setMenuOpen(false);
  }

  function deleteChat(id) {
    if (id === pendingId) controllerRef.current?.abort();
    setChats((all) => all.filter((chat) => chat.id !== id));
    if (id === activeId) setActiveId(null);
  }

  return (
    <div className="app">
      <aside className={`sidebar ${menuOpen ? "open" : ""}`}>
        <div className="brand"><i>D</i>DemoBank</div>
        <button className="new-chat" onClick={() => openChat(null)}>
          ＋ New conversation
        </button>

        <h2>This session</h2>
        <nav className="history">
          {chats.length === 0 && <p>Your conversations will appear here.</p>}
          {chats.map((chat) => {
            const answer = chat.messages.find((m) => m.role === "assistant" && !m.error);
            return (
              <div key={chat.id} className={`history-item ${chat.id === activeId ? "active" : ""}`}>
                <button className="history-open" onClick={() => openChat(chat.id)}>
                  <strong>{shorten(chat.messages[0].content, 42)}</strong>
                  <small>
                    {chat.id === pendingId
                      ? "Waiting for an answer…"
                      : shorten(plain(answer?.content ?? "No answer yet"), 70)}
                  </small>
                </button>
                <button className="history-delete" onClick={() => deleteChat(chat.id)} aria-label="Delete conversation">
                  ×
                </button>
              </div>
            );
          })}
        </nav>
        <p className="privacy">Never share your PIN, OTP, password or card number.</p>
      </aside>
      {menuOpen && <div className="backdrop" onClick={() => setMenuOpen(false)} />}

      <main>
        <header>
          <button className="menu" onClick={() => setMenuOpen(true)} aria-label="Show conversations">☰</button>
          Customer support
        </header>

        <section className="chat">
          <div className="column">
            {messages.length === 0 ? (
              <>
                <div className="hero">
                  <h1>How can we help you today?</h1>
                  <div className="card" aria-hidden="true">
                    <b>DemoBank</b>
                    <span className="chip" />
                    <span>•••• •••• •••• 4821</span>
                  </div>
                </div>
                <div className="topics">
                  {topics.map(([title, text]) => (
                    <button key={title} onClick={() => send(text)} disabled={loading}>
                      <strong>{title}</strong>
                      <small>{text}</small>
                    </button>
                  ))}
                </div>
              </>
            ) : (
              <div role="log" aria-live="polite">
                {messages.map((m, i) => (
                  <div key={`${activeId}-${i}`} className={`bubble ${m.role} ${m.error ? "error" : ""}`}>
                    <Answer
                      message={m}
                      onGrow={() => endRef.current?.scrollIntoView({ block: "end" })}
                    />
                  </div>
                ))}
                {pendingId === activeId && <div className="bubble assistant">Typing…</div>}
              </div>
            )}
            <div ref={endRef} />
          </div>
        </section>

        <footer>
          {hasCard && <p className="warning" role="alert">Remove the card number to send your message.</p>}
          <form onSubmit={(e) => { e.preventDefault(); send(); }}>
            <input
              value={question}
              onChange={(e) => setQuestion(e.target.value)}
              placeholder="Ask about your account or card"
              aria-label="Your question"
              maxLength={2000}
            />
            {loading ? (
              <button key="stop" type="button" onClick={() => controllerRef.current?.abort()}>Stop</button>
            ) : (
              <button key="send" disabled={!question.trim() || hasCard}>Send</button>
            )}
          </form>
          <p className="note">AI answers can be wrong. Verify important details with DemoBank.</p>
        </footer>
      </main>
    </div>
  );
}