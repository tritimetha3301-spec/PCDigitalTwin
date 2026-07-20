/* DOM rendering for live payloads received over Socket.IO. */
const $ = id => document.getElementById(id);
const text = (id, value) => { $(id).textContent = value ?? 'N/A'; };
const percent = (id, value) => { $(id).style.width = `${value || 0}%`; };
const gb = value => `${Number(value).toFixed(2)} GB`;
function renderDashboard(data) {
  const { system, cpu, memory, disk, network, battery, gpu, processes } = data;
  text('hostname', system.hostname); text('operating-system', system.os); text('current-time', system.current_time); text('uptime', `Uptime: ${system.uptime}`);
  text('cpu-name', cpu.name); text('cpu-details', `${cpu.cores} physical · ${cpu.logical_cores} logical cores`); text('cpu-usage', `${cpu.usage}%`); text('cpu-frequency', cpu.frequency ? `${cpu.frequency} MHz` : 'Frequency unavailable'); text('cpu-temperature', cpu.temperature ? `Temp: ${cpu.temperature}°C` : 'Temp: N/A'); percent('cpu-bar', cpu.usage);
  text('memory-usage', `${memory.usage}%`); text('memory-used', `${gb(memory.used)} used`); text('memory-total', `${gb(memory.total)} total`); percent('memory-bar', memory.usage);
  text('disk-usage', `${disk.usage}%`); text('disk-free', `${gb(disk.free)} free`); text('disk-total', `${gb(disk.total)} total`); percent('disk-bar', disk.usage);
  text('battery-percent', battery.available ? `${battery.percent}%` : 'N/A'); text('battery-state', battery.available ? (battery.plugged ? 'Plugged in' : 'On battery') : 'No battery detected'); percent('battery-bar', battery.percent || 0);
  text('gpu-usage', gpu.available ? `GPU: ${gpu.usage}%` : 'GPU: N/A'); text('download-speed', network.download.toFixed(3)); text('upload-speed', network.upload.toFixed(3)); text('network-total', `${network.received_total} / ${network.sent_total} MiB`);
  $('process-list').innerHTML = processes.map(p => `<div class="process-row"><span title="${p.name}">${p.name} <small>PID ${p.pid}</small></span><span>${p.cpu}%</span><span>${p.memory}%</span></div>`).join('') || '<p>No processes available.</p>';
  pushChart(charts.cpu, [cpu.usage]); pushChart(charts.memory, [memory.usage]); pushChart(charts.disk, [disk.usage]); pushChart(charts.network, [network.download, network.upload]);
}
