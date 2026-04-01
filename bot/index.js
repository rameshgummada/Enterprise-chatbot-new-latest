const express = require('express');
const fetch = require('node-fetch');

const app = express();
app.use(express.json());

const PORT = process.env.PORT || 3978;
const BACKEND_URL = process.env.BACKEND_URL || 'http://127.0.0.1:8000/chat';

app.post('/api/messages', async (req, res) => {
  const userMessage = req.body?.text || 'Hello';

  try {
    const response = await fetch(BACKEND_URL, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ message: userMessage, user: 'teams-user' })
    });

    const data = await response.json();
    res.json({ reply: data.reply });
  } catch (error) {
    res.status(500).json({ reply: 'Bot backend error', details: error.message });
  }
});

app.listen(PORT, () => {
  console.log(`Bot stub listening on http://127.0.0.1:${PORT}`);
});
