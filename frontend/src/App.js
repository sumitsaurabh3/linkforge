import { useState, useEffect } from "react";
import "./App.css";

function App() {

  const [url, setUrl] = useState("");
  const [shortUrl, setShortUrl] = useState("");
  const [analytics, setAnalytics] = useState(null);
  const [error, setError] = useState("");
  const [copied, setCopied] = useState(false);
  const [history, setHistory] = useState([]);
  // load history from localStorage
  useEffect(() => {
    const saved = localStorage.getItem("history");

    if (saved) {
      setHistory(JSON.parse(saved));
    }
  }, []);
  // save history whenever it changes
  useEffect(() => {
    localStorage.setItem("history", JSON.stringify(history));
  }, [history]);

  const shortenUrl = async () => {

    setError("");

    const response = await fetch("http://127.0.0.1:8000/shorten", {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({ url })
    });

    if (response.status === 429) {
      setError("Too many requests. Please wait 60 seconds.");
      return;
    }

    const data = await response.json();

    setShortUrl(data.short_url);

    const newEntry = {
      original: url,
      short: data.short_url
    };
    setHistory((prevHistory) => [newEntry, ...prevHistory]);

  };

  const copyLink = () => {

    navigator.clipboard.writeText(shortUrl);

    setCopied(true);

    setTimeout(() => {
      setCopied(false);
    }, 2000);

  };

  const getAnalytics = async () => {

    const code = shortUrl.split("/").pop();

    const response = await fetch(
      `http://127.0.0.1:8000/analytics/${code}`
    );

    const data = await response.json();
    setAnalytics(data);

  };

  return (

    <div className="container">

      <div className="card">

        <h1>LinkForge</h1>

        <input
          type="text"
          placeholder="Enter your URL..."
          value={url}
          onChange={(e) => setUrl(e.target.value)}
        />

        <button onClick={shortenUrl}>
          Shorten URL
        </button>

        {error && (
          <p className="error">{error}</p>
        )}

        {shortUrl && (

          <div className="result">

            <p className="label">Short Link</p>

            <a href={shortUrl}>{shortUrl}</a>

            <div className="actions">

              <button onClick={copyLink}>
                Copy
              </button>

              <button onClick={getAnalytics}>
                Analytics
              </button>

            </div>

            {copied && (
              <p className="copied">Copied!</p>
            )}

          </div>

        )}

        {analytics && (

          <div className="analytics">

            <h3>Analytics</h3>

            <p>Original URL: {analytics.original_url}</p>

            <p>Clicks: {analytics.clicks}</p>

          </div>

        )}

        {history.length > 0 && (

          <div className="history">

            <h3>Link History</h3>

            <table>

              <thead>
                <tr>
                  <th>Original URL</th>
                  <th>Short URL</th>
                </tr>
              </thead>

              <tbody>

                {history.map((item, index) => (

                  <tr key={index}>
                    <td>{item.original}</td>
                    <td>
                      <a href={item.short}>{item.short}</a>
                    </td>
                  </tr>

                ))}

              </tbody>

            </table>

          </div>

        )}

      </div>

    </div>
  );
}

export default App;