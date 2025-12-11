// static/script.js (final)
const vsSelect = document.getElementById("vsSelect");
const coinsSelect = document.getElementById("coinsSelect");
const predictCoin = document.getElementById("predictCoin");
const predictPrice = document.getElementById("predictPrice");
const predict24h = document.getElementById("predict24h");
const predict7d = document.getElementById("predict7d");
const btnPredict = document.getElementById("btnPredict");
const predictResult = document.getElementById("predictResult");

const cardsContainer = document.getElementById("cards");
const mainChartCtx = document.getElementById("mainChart").getContext("2d");

const alertCoin = document.getElementById("alertCoin");
const alertPrice = document.getElementById("alertPrice");
const alertType = document.getElementById("alertType");
const btnAddAlert = document.getElementById("btnAddAlert");
const alertsList = document.getElementById("alertsList");

const btnConvert = document.getElementById("btnConvert");
const convertAmount = document.getElementById("convertAmount");
const convertFrom = document.getElementById("convertFrom");
const convertTo = document.getElementById("convertTo");
const convertResult = document.getElementById("convertResult");

const statusBox = document.getElementById("statusBox");
const themeToggle = document.getElementById("themeToggle");

const TOP5 = ["bitcoin","ethereum","solana","ripple","cardano"];
let latestMarketMap = {};
let alertStore = [];
let mainChart = null;

// init theme
(function initTheme(){
  const t = localStorage.getItem("theme") || "dark";
  document.documentElement.setAttribute("data-theme", t);
})();
themeToggle.addEventListener("click", ()=>{
  const cur = document.documentElement.getAttribute("data-theme");
  const next = cur === "dark" ? "light" : "dark";
  document.documentElement.setAttribute("data-theme", next);
  localStorage.setItem("theme", next);
});

// populate selects with top5
function populateSelects(){
  coinsSelect.innerHTML = "";
  alertCoin.innerHTML = "";
  predictCoin.innerHTML = "";
  TOP5.forEach(id=>{
    const label = id.toUpperCase();
    const opt = document.createElement("option"); opt.value = id; opt.textContent = label; coinsSelect.appendChild(opt);
    const o2 = opt.cloneNode(true); alertCoin.appendChild(o2);
    const o3 = opt.cloneNode(true); predictCoin.appendChild(o3);
  });
  // choose first 3
  for(let i=0;i<Math.min(3, coinsSelect.options.length); i++) coinsSelect.options[i].selected = true;
  coinsSelect.addEventListener("change", updateSelection);
  vsSelect.addEventListener("change", updateSelection);
}
populateSelects();

async function loadMarket(){
  statusBox.textContent = "Carregando mercado...";
  try {
    const vs = vsSelect.value || "usd";
    const res = await fetch(`/api/market?vs=${vs}`);
    const data = await res.json();
    if(data.error){ statusBox.textContent = "Erro: "+data.error; return; }
    renderMarketCards(data);
    statusBox.textContent = "Market loaded";
  } catch(e){
    statusBox.textContent = "Erro carregando market: " + e.message;
  }
}

function renderMarketCards(list){
  cardsContainer.innerHTML = "";
  list.forEach(item=>{
    latestMarketMap[item.id] = item;
    const price = item.current_price;
    const change24 = (item.price_change_percentage_24h || 0).toFixed(2);
    const change7d = (item.price_change_percentage_7d_in_currency || 0).toFixed(2);
    const change30d = (item.price_change_percentage_30d_in_currency || 0).toFixed(2);

    const div = document.createElement("div"); div.className = "card";
    div.innerHTML = `
      <div class="price-row">
        <div>
          <h4>${(item.symbol||item.id).toUpperCase()}</h4>
          <div class="muted">${item.name}</div>
        </div>
        <div>
          <div class="price-big">${formatNumber(price)}</div>
          <div class="muted">Mkt cap: ${formatNumber(item.market_cap)}</div>
        </div>
      </div>
      <div style="margin-top:10px">
        <span class="change ${change24>=0?'up':'down'}">${change24}% (24h)</span>
        <span style="margin-left:8px" class="muted">${change7d}% (7d)</span>
        <span style="margin-left:8px" class="muted">${change30d}% (30d)</span>
      </div>
    `;
    cardsContainer.appendChild(div);
  });
}

function formatNumber(v){
  if(v==null) return "n/a";
  if(Math.abs(v)>=1000) return Intl.NumberFormat().format(Math.round(v));
  return Number(v).toLocaleString(undefined,{maximumFractionDigits:6});
}

async function updateSelection(){
  const selected = Array.from(coinsSelect.selectedOptions).map(o=>o.value);
  if(selected.length===0) return;
  const coin = selected[0];
  try {
    const res = await fetch(`/api/dashboard?coins=${selected.join(",")}&days=7`);
    const data = await res.json();
    if(data.error){ console.error(data.error); return; }
    const series = data[coin];
    renderMainChart(coin, series);
    // show price immediately from market map
    const info = latestMarketMap[coin];
    if(info){
      predictPrice.value = info.current_price || 0;
      predict24h.value = info.price_change_percentage_24h || 0;
      predict7d.value = info.price_change_percentage_7d_in_currency || 0;
    }
  } catch(e){ console.error(e); }
}

function renderMainChart(coin, series){
  if(!series) return;
  const labels = series.timestamps.map(t=> new Date(t).toLocaleString());
  const prices = series.prices;
  if(mainChart){
    mainChart.data.labels = labels;
    mainChart.data.datasets[0].data = prices;
    mainChart.update();
  } else {
    mainChart = new Chart(mainChartCtx, {
      type: 'line',
      data: { labels, datasets: [{ label: coin.toUpperCase(), data: prices, borderWidth: 2, tension: 0.2, borderColor: '#37d6ff', backgroundColor: 'rgba(55,214,255,0.04)' }] },
      options: { responsive:true, plugins:{legend:{display:false}}, scales:{x:{grid:{color:'rgba(255,255,255,0.02)'}}, y:{grid:{color:'rgba(255,255,255,0.02)'}}} }
    });
  }
}

btnPredict.addEventListener("click", async ()=>{
  const coin = predictCoin.value;
  const price = parseFloat(predictPrice.value||0);
  const p24 = parseFloat(predict24h.value||0);
  const p7 = parseFloat(predict7d.value||0);
  predictResult.textContent = "Aguardando previsão...";
  try{
    const res = await fetch("/api/predict", {
      method:"POST",
      headers: {"Content-Type":"application/json"},
      body: JSON.stringify({ coin, price, price_change_24h: p24, price_change_7d: p7 })
    });
    const json = await res.json();
    if(json.error){ predictResult.textContent = "Erro: " + json.error; return; }
    predictResult.innerHTML = `<div>Recomendação: <strong>${json.recommendation}</strong></div>`;
  }catch(e){ predictResult.textContent = "Erro ao solicitar previsão"; }
});

btnConvert && btnConvert.addEventListener("click", async ()=>{
  const amount = parseFloat(convertAmount.value || 1);
  const from = convertFrom.value;
  const to = convertTo.value;
  convertResult.textContent = "Convertendo...";
  try{
    const res = await fetch(`/api/convert?amount=${amount}&from=${from}&to=${to}`);
    const json = await res.json();
    if(json.error) convertResult.textContent = "Erro: "+json.error;
    else convertResult.textContent = `${amount} ${from} = ${json.converted} ${to}`;
  }catch(e){ convertResult.textContent = "Erro na conversão"; }
});

btnAddAlert.addEventListener("click", ()=>{
  const coin = alertCoin.value;
  const price = parseFloat(alertPrice.value);
  const type = alertType.value;
  if(!coin || !price) return alert("Preencha coin e price");
  alertStore.push({coin, price, type});
  renderAlerts();
});
function renderAlerts(){
  alertsList.innerHTML = "";
  alertStore.forEach((a, idx)=>{
    const div = document.createElement("div");
    div.className = "alert-item";
    div.innerHTML = `<div>${a.coin.toUpperCase()} ${a.type} ${a.price}</div>
                     <div><button class="btn" data-i="${idx}">Remover</button></div>`;
    alertsList.appendChild(div);
  });
  alertsList.querySelectorAll("button").forEach(b=> b.addEventListener("click", (e)=>{
    const i = parseInt(e.target.dataset.i); alertStore.splice(i,1); renderAlerts();
  }));
}

async function pollingLoop(){
  try{
    const vs = vsSelect.value || "usd";
    const res = await fetch(`/api/market?vs=${vs}`);
    const data = await res.json();
    if(data.error){ statusBox.textContent = data.error; }
    else renderMarketCards(data);
    checkAlerts(data);
    statusBox.textContent = "Última atualização: " + new Date().toLocaleTimeString();
  }catch(e){
    statusBox.textContent = "Erro polling: " + e.message;
  }finally{
    setTimeout(pollingLoop, 5000);
  }
}

function checkAlerts(data){
  if(!data) return;
  alertStore.forEach(a=>{
    const item = data.find(d=> d.id === a.coin);
    if(!item) return;
    const price = item.current_price;
    if(a.type === "high" && price >= a.price) alert(`ALERTA: ${a.coin.toUpperCase()} >= ${a.price}`);
    if(a.type === "low" && price <= a.price) alert(`ALERTA: ${a.coin.toUpperCase()} <= ${a.price}`);
  });
}

// bootstrap
(async function init(){
  await loadMarket();
  updateSelection();
  pollingLoop();
})();

// helper loadMarket (placed last to keep code shorter)
async function loadMarket(){
  statusBox.textContent = "Carregando mercado...";
  try {
    const vs = vsSelect.value || "usd";
    const res = await fetch(`/api/market?vs=${vs}`);
    const data = await res.json();
    if(data.error){ statusBox.textContent = "Erro: "+data.error; return; }
    renderMarketCards(data);
    // prefill selects with TOP5
    TOP5.forEach(id=>{
      const opt = Array.from(coinsSelect.options).find(o=>o.value===id);
      if(opt) opt.selected = true;
    });
    updateSelection();
    statusBox.textContent = "Market loaded";
  } catch(e){
    statusBox.textContent = "Erro: " + e.message;
  }
}