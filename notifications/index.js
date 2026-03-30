const express = require('express');
const http = require('http');
const { Server } = require('socket.io');
const cors = require('cors');

const app = express();
app.use(cors());
app.use(express.json());

const server = http.createServer(app);
const io = new Server(server, {
  cors: {
    origin: "*",
    methods: ["GET", "POST"]
  }
});

app.post('/notify', (req, res) => {
  const { message, po_id, status } = req.body;
  console.log(`Notification received: ${message} (PO: ${po_id}, Status: ${status})`);
  
  io.emit('notification', {
    message,
    po_id,
    status,
    timestamp: new Date()
  });
  
  res.status(200).send({ success: true });
});

io.on('connection', (socket) => {
  console.log('A client connected for notifications');
  socket.on('disconnect', () => {
    console.log('Client disconnected');
  });
});

const PORT = process.env.PORT || 3000;
server.listen(PORT, () => {
  console.log(`Notification service running on port ${PORT}`);
});
