from pathlib import Path

path = Path(r"C:\Users\user\OneDrive\Desktop\29-lesson\front\29-lesson\src\App.jsx")
content = """import { useState } from \"react\";
import \"./App.css\";

const initialContacts = [
  {
    id: 1,
    name: \"Ali\",
    avatar: \"A\",
    status: \"online\",
    color: \"linear-gradient(135deg, #4f46e5, #2563eb)\",
  },
  {
    id: 2,
    name: \"Mina\",
    avatar: \"M\",
    status: \"typing...\",
    color: \"linear-gradient(135deg, #ec4899, #fb923c)\",
  },
  {
    id: 3,
    name: \"Diyor\",
    avatar: \"D\",
    status: \"voice note\",
    color: \"linear-gradient(135deg, #10b981, #0f766e)\",
  },
];

const initialMessages = {
  1: [
    { id: 1, sender: \"contact\", text: \"Salom! Bugun qayerga chiqamiz?\", time: \"09:12\" },
    { id: 2, sender: \"me\", text: \"Keling, coffee boramiz :)\", time: \"09:15\" },
  ],
  2: [{ id: 1, sender: \"contact\", text: \"Yangi loyiha haqida o'ylab turaman\", time: \"08:40\" }],
  3: [{ id: 1, sender: \"contact\", text: \"Video yubordim, ko'rib chiqing :)\", time: \"07:55\" }],
};

function App() {
  const [userName, setUserName] = useState(\"\");
  const [joined, setJoined] = useState(false);
  const [contacts, setContacts] = useState(initialContacts);
  const [selectedContactId, setSelectedContactId] = useState(initialContacts[0].id);
  const [messagesByContact, setMessagesByContact] = useState(initialMessages);
  const [draft, setDraft] = useState(\"\");
  const [newContactName, setNewContactName] = useState(\"\");

  const selectedContact = contacts.find((contact) => contact.id === selectedContactId);

  const joinChat = () => {
    if (!userName.trim()) return;
    setJoined(true);
  };

  const addContact = () => {
    if (!newContactName.trim()) return;

    const newContact = {
      id: Date.now(),
      name: newContactName.trim(),
      avatar: newContactName.trim().slice(0, 1).toUpperCase(),
      status: \"new\",
      color: \"linear-gradient(135deg, #7c3aed, #3b82f6)\",
    };

    setContacts((prev) => [newContact, ...prev]);
    setMessagesByContact((prev) => ({ ...prev, [newContact.id]: [] }));
    setSelectedContactId(newContact.id);
    setNewContactName(\"\");
  };

  const sendMessage = (type = \"text\", mediaType = \"\") => {
    if (!draft.trim() && type === \"text\") return;

    const time = new Date().toLocaleTimeString([], { hour: \"2-digit\", minute: \"2-digit\" });
    const newMessage =
      type === \"media\"
        ? {
            id: Date.now(),
            sender: \"me\",
            type: \"media\",
            mediaType,
            text: mediaType === \"image\" ? \"Image sent\" : \"Video sent\",
            time,
          }
        : {
            id: Date.now(),
            sender: \"me\",
            type: \"text\",
            text: draft.trim(),
            time,
          };

    setMessagesByContact((prev) => ({
      ...prev,
      [selectedContactId]: [...(prev[selectedContactId] || []), newMessage],
    }));

    setDraft(\"\");
  };

  const addEmoji = (emoji) => {
    setDraft((prev) => prev + emoji);
  };

  if (!joined) {
    return (
      <div className=\"login\">
        <div className=\"login-card\">
          <div className=\"login-badge\">TG</div>
          <h1>Telegram-style chat</h1>
          <p>Enter your name to open your messaging app.</p>

          <input
            placeholder=\"Your name\"
            value={userName}
            onChange={(e) => setUserName(e.target.value)}
            onKeyDown={(e) => e.key === \"Enter\" && joinChat()}
          />

          <button onClick={joinChat}>Open chat</button>
        </div>
      </div>
    );
  }

  return (
    <div className=\"app-shell\">
      <aside className=\"sidebar\">
        <div className=\"sidebar-top\">
          <div className=\"profile-card\">
            <div className=\"avatar large\">{userName.charAt(0).toUpperCase()}</div>
            <div>
              <h3>{userName}</h3>
              <p>online · Telegram</p>
            </div>
          </div>

          <div className=\"search-box\">🔎 Search chats</div>
        </div>

        <div className=\"contacts-list\">
          {contacts.map((contact) => (
            <button
              key={contact.id}
              className={`contact-item ${selectedContactId === contact.id ? \"active\" : \"\"}`}
              onClick={() => setSelectedContactId(contact.id)}
            >
              <div className=\"avatar\" style={{ background: contact.color }}>
                {contact.avatar}
              </div>
              <div className=\"contact-info\">
                <strong>{contact.name}</strong>
                <span>{contact.status}</span>
              </div>
            </button>
          ))}
        </div>

        <div className=\"sidebar-footer\">
          <input
            placeholder=\"Add contact\"
            value={newContactName}
            onChange={(e) => setNewContactName(e.target.value)}
            onKeyDown={(e) => e.key === \"Enter\" && addContact()}
          />
          <button onClick={addContact}>+ Add</button>
        </div>
      </aside>

      <main className=\"chat-panel\">
        <header className=\"chat-header\">
          <div className=\"avatar\" style={{ background: selectedContact?.color }}>
            {selectedContact?.avatar}
          </div>
          <div>
            <h2>{selectedContact?.name}</h2>
            <p>{selectedContact?.status}</p>
          </div>
        </header>

        <div className=\"messages-area\">
          {(messagesByContact[selectedContactId] || []).map((msg) => (
            <div key={msg.id} className={`bubble ${msg.sender === \"me\" ? \"me\" : \"them\"}`}>
              {msg.type === \"media\" ? (
                <div className={`media-pill ${msg.mediaType}`}>
                  <span>{msg.mediaType === \"image\" ? \"📷\" : \"🎥\"}</span>
                  <strong>{msg.text}</strong>
                </div>
              ) : (
                <p>{msg.text}</p>
              )}
              <small>{msg.time}</small>
            </div>
          ))}
        </div>

        <div className=\"composer\">
          <div className=\"emoji-row\">
            <button onClick={() => addEmoji(\"😊\")}>😊</button>
            <button onClick={() => addEmoji(\"😂\")}>😂</button>
            <button onClick={() => addEmoji(\"❤️\")}>❤️</button>
            <button onClick={() => addEmoji(\"🔥\")}>🔥</button>
            <button onClick={() => addEmoji(\"👍\")}>👍</button>
          </div>

          <div className=\"composer-row\">
            <button className=\"icon-btn\" onClick={() => sendMessage(\"media\", \"image\")}>📷</button>
            <button className=\"icon-btn\" onClick={() => sendMessage(\"media\", \"video\")}>🎥</button>
            <input
              value={draft}
              placeholder={`Write to ${selectedContact?.name}...`}
              onChange={(e) => setDraft(e.target.value)}
              onKeyDown={(e) => e.key === \"Enter\" && sendMessage()}
            />
            <button className=\"send-btn\" onClick={() => sendMessage()}>➤</button>
          </div>
        </div>
      </main>
    </div>
  );
}

export default App;
"""
path.write_text(content, encoding="utf-8")
print(path.read_text(encoding="utf-8"))
