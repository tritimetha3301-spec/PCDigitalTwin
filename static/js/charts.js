/* Shared Chart.js setup for the 60-second rolling histories. */
const HISTORY_LENGTH = 60;
const chartOptions = (unit = '%') => ({ responsive: true, maintainAspectRatio: false, animation: false, plugins: { legend: { labels: { color: '#93a0c2', boxWidth: 10 } } }, scales: { x: { display: false }, y: { beginAtZero: true, suggestedMax: unit === '%' ? 100 : undefined, ticks: { color: '#93a0c2', callback: value => `${value}${unit}` }, grid: { color: '#283252' } } } });
function makeChart(id, datasets, unit) { return new Chart(document.getElementById(id), { type: 'line', data: { labels: [], datasets }, options: chartOptions(unit) }); }
const charts = {
  cpu: makeChart('cpu-chart', [{ label:'CPU', data:[], borderColor:'#42d3ff', backgroundColor:'rgba(66,211,255,.12)', fill:true, tension:.35, pointRadius:0 }], '%'),
  memory: makeChart('memory-chart', [{ label:'Memory', data:[], borderColor:'#8b7cff', backgroundColor:'rgba(139,124,255,.12)', fill:true, tension:.35, pointRadius:0 }], '%'),
  disk: makeChart('disk-chart', [{ label:'Disk', data:[], borderColor:'#50e3a4', backgroundColor:'rgba(80,227,164,.12)', fill:true, tension:.35, pointRadius:0 }], '%'),
  network: makeChart('network-chart', [{ label:'Download', data:[], borderColor:'#42d3ff', tension:.35, pointRadius:0 }, { label:'Upload', data:[], borderColor:'#ffb45b', tension:.35, pointRadius:0 }], ' MiB/s')
};
function pushChart(chart, values) { chart.data.labels.push(''); chart.data.datasets.forEach((set, index) => set.data.push(values[index])); if (chart.data.labels.length > HISTORY_LENGTH) { chart.data.labels.shift(); chart.data.datasets.forEach(set => set.data.shift()); } chart.update(); }
