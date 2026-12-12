import { useState } from "react";
import Editor from "@monaco-editor/react";
import {
  Database,
  Sparkles,
  Play,
  Copy,
  Check,
  Code2,
  Terminal,
  LoaderCircle,
  AlertCircle,
} from "lucide-react";

import { generateSQL } from "./services/api";
import "./App.css";

function App() {
  const [database, setDatabase] = useState("postgresql");
  const [question, setQuestion] = useState("");
  const [generatedSQL, setGeneratedSQL] = useState("");
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");
  const [copied, setCopied] = useState(false);

  const handleGenerate = async () => {
    if (question.trim().length < 3) {
      setError("Please enter a meaningful question.");
      return;
    }

    setLoading(true);
    setError("");
    setGeneratedSQL("");

    try {
      const result = await generateSQL(question, database);
      setGeneratedSQL(result.generated_sql);
    } catch (err) {
      setError(
        err.response?.data?.detail ||
          "Unable to generate SQL. Check that the backend is running."
      );
    } finally {
      setLoading(false);
    }
  };

  const handleCopy = async () => {
    if (!generatedSQL) return;

    try {
      await navigator.clipboard.writeText(generatedSQL);
      setCopied(true);
      setTimeout(() => setCopied(false), 1800);
    } catch {
      setError("Unable to copy SQL to clipboard.");
    }
  };

  return (
    <div className="app-shell">
      <aside className="sidebar">
        <div className="brand">
          <div className="brand-icon">
            <Database size={22} />
          </div>
          <div>
            <h2>QueryCraft</h2>
            <span>AI SQL STUDIO</span>
          </div>
        </div>

        <div className="sidebar-section">
          <p className="section-label">WORKSPACE</p>
          <div className="nav-item active">
            <Code2 size={18} />
            <span>SQL Generator</span>
          </div>
          <div className="nav-item">
            <Database size={18} />
            <span>Databases</span>
          </div>
          <div className="nav-item">
            <Terminal size={18} />
            <span>Query History</span>
          </div>
        </div>

        <div className="sidebar-bottom">
          <div className="status-dot" />
          <span>AI Engine Ready</span>
        </div>
      </aside>

      <main className="main-content">
        <header className="topbar">
          <div>
            <span className="breadcrumb">Workspace /</span>
            <strong> SQL Generator</strong>
          </div>
          <div className="topbar-right">
            <span className="online-indicator" />
            <span>Backend Connected</span>
          </div>
        </header>

        <div className="workspace">
          <section className="welcome-section">
            <div className="eyebrow">
              <Sparkles size={14} />
              INTELLIGENT SQL GENERATION
            </div>

            <h1>
              Turn your ideas into
              <span> SQL queries.</span>
            </h1>

            <p>
              Describe what you need in plain English. QueryCraft AI
              generates database-aware SQL using your schema.
            </p>
          </section>

          <section className="query-card">
            <div className="card-heading">
              <div>
                <h3>Build your query</h3>
                <p>Choose a database and describe your request.</p>
              </div>
              <span className="ai-badge">
                <Sparkles size={13} /> Gemini AI
              </span>
            </div>

            <label className="field-label">DATABASE ENGINE</label>

            <div className="database-options">
              <button
                type="button"
                className={`database-option ${
                  database === "postgresql" ? "selected" : ""
                }`}
                onClick={() => setDatabase("postgresql")}
              >
                <Database size={19} />
                <span>PostgreSQL</span>
                {database === "postgresql" && (
                  <Check size={16} className="selected-check" />
                )}
              </button>

              <button
                type="button"
                className={`database-option ${
                  database === "mysql" ? "selected" : ""
                }`}
                onClick={() => setDatabase("mysql")}
              >
                <Database size={19} />
                <span>MySQL</span>
                {database === "mysql" && (
                  <Check size={16} className="selected-check" />
                )}
              </button>
            </div>

            <label className="field-label question-label">
              WHAT DO YOU WANT TO KNOW?
            </label>

            <textarea
              className="question-input"
              value={question}
              onChange={(event) => setQuestion(event.target.value)}
              placeholder="Example: Show the names and salaries of employees earning more than 60000, ordered by highest salary..."
              rows={4}
            />

            <div className="query-footer">
              <span>Natural language input</span>

              <button
                type="button"
                className="generate-button"
                onClick={handleGenerate}
                disabled={loading || question.trim().length < 3}
              >
                {loading ? (
                  <>
                    <LoaderCircle size={17} className="spin" />
                    Generating...
                  </>
                ) : (
                  <>
                    <Sparkles size={17} />
                    Generate SQL
                    <Play size={14} />
                  </>
                )}
              </button>
            </div>
          </section>

          {error && (
            <div className="error-message">
              <AlertCircle size={18} />
              {error}
            </div>
          )}

          <section className="editor-card">
            <div className="editor-header">
              <div className="editor-title">
                <div className="editor-icon">
                  <Code2 size={17} />
                </div>
                <div>
                  <h3>Generated SQL</h3>
                  <span>
                    {generatedSQL
                      ? `${database.toUpperCase()} · Validated query`
                      : "Your generated query will appear here"}
                  </span>
                </div>
              </div>

              <button
                type="button"
                className="copy-button"
                onClick={handleCopy}
                disabled={!generatedSQL}
              >
                {copied ? <Check size={15} /> : <Copy size={15} />}
                {copied ? "Copied" : "Copy SQL"}
              </button>
            </div>

            <Editor
              height="280px"
              language="sql"
              theme="vs-dark"
              value={
                generatedSQL ||
                "-- Your AI-generated SQL query will appear here."
              }
              options={{
                readOnly: true,
                minimap: { enabled: false },
                fontSize: 14,
                lineNumbers: "on",
                scrollBeyondLastLine: false,
                automaticLayout: true,
                padding: { top: 18 },
              }}
            />

            <div className="editor-footer">
              <span>
                <span className="status-dot" />
                {generatedSQL ? "SQL validated" : "Waiting for generation"}
              </span>
              <span>{database.toUpperCase()}</span>
            </div>
          </section>

          <footer className="page-footer">
            <span>QueryCraft AI</span>
            <span>Built for intelligent database querying.</span>
          </footer>
        </div>
      </main>
    </div>
  );
}

export default App;
