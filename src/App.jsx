import { useEffect, useState } from "react";
import { io } from "socket.io-client";
import "./App.css";

const socket = io("http://localhost:3000");

function App() {
  const [name, setName] = useState("");
  const [joined, setJoined] = useState(false);

  const [message, setMessage] = useState("");
  const [messages, setMessages] = useState([]);

  useEffect(() => {
    socket.on("receive-message", (data) => {
      setMessages((old) => [...old, data]);
    });

    return () => socket.off("receive-message");
  }, []);

  const joinChat = () => {
    if (!name.trim()) return;
    setJoined(true);
  };

  const sendMessage = () => {
    if (!message.trim()) return;

    socket.emit("send-message", {
      name,
      text: message,
    });

    setMessage("");
  };

  if (!joined) {
    return (
      <div className="login">
        <div className="login-card">
          <h1>💬 Mini Chat</h1>

          <input
            placeholder="Ismingiz..."
            value={name}
            onChange={(e) => setName(e.target.value)}
          />

          <button onClick={joinChat}>Chatga Kirish</button>
        </div>
      </div>
    );
  }

  return (
    <div className="container">
      <div className="chat">

        <div className="header">
          💬 Mini Chat
        </div>

        <div className="messages">

          {messages.map((item, index) => (

            <div
              key={index}
              className={
                item.name === name
                  ? "message my-message"
                  : "message other-message"
              }
            >
              <span>{item.name}</span>

              <p>{item.text}</p>

            </div>

          ))}

        </div>

        <div className="bottom">

          <input
            value={message}
            placeholder="Xabar yozing..."
            onChange={(e) => setMessage(e.target.value)}
            onKeyDown={(e) => e.key === "Enter" && sendMessage()}
          />

          <button onClick={sendMessage}>
            ➤
          </button>

        </div>

      </div>
    </div>
  );
}

export default App;