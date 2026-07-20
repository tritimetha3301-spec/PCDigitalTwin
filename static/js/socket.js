/* Socket connection handling, including automatic reconnection. */
const socket = io({ reconnection: true, reconnectionDelay: 1000, reconnectionAttempts: Infinity });
socket.on('connect', () => { const status = document.getElementById('connection-status'); status.textContent = '● Live connection'; status.classList.add('online'); });
socket.on('disconnect', () => { const status = document.getElementById('connection-status'); status.textContent = '● Reconnecting…'; status.classList.remove('online'); });
socket.on('system_update', renderDashboard);
