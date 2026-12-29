const $ = (id) => document.getElementById(id);
const STATUS = { 'Нове': 's1', 'Готується': 's2', 'Готове': 's3', 'Видане': 's4' };

async function refresh() {
  const res = await fetch('/api/orders');
  if (!res.ok) return;
  $('login').hidden = true;
  $('panel').hidden = false;
  const orders = await res.json();
  const revenue = orders.reduce((sum, o) => sum + o.total, 0);
  const open = orders.filter((o) => o.status !== 'Видане').length;
  $('summary').innerHTML = `<div><b>${orders.length}</b>замовлень</div><div><b>${open}</b>в роботі</div><div><b>${revenue} грн</b>виручка</div>`;
  $('orders').innerHTML = '';
  for (const order of orders) {
    const card = document.createElement('article');
    card.className = 'order ' + STATUS[order.status];
    const items = order.items.map((i) => `<li>${i.name} × ${i.qty}</li>`).join('');
    card.innerHTML = `<h3>№${order.id} · столик ${order.table_no}</h3><ul>${items}</ul>
      <p>${order.total} грн <span class="pill ${STATUS[order.status]}">${order.status}</span></p>`;
    if (order.status !== 'Видане') {
      const button = document.createElement('button');
      button.textContent = 'Наступний статус →';
      button.onclick = async () => {
        await fetch(`/api/orders/${order.id}`, { method: 'PATCH' });
        refresh();
      };
      card.append(button);
    }
    $('orders').append(card);
  }
  const stats = await (await fetch('/api/stats')).json();
  const max = Math.max(1, ...stats.map((s) => s.revenue));
  $('stats').innerHTML = stats.map((s) => `<div class="row"><span>${s.name} (${s.qty})</span>
    <i style="width:${(s.revenue / max) * 45}%;"></i><b>${s.revenue} грн</b></div>`).join('');
}

$('login').onsubmit = async (event) => {
  event.preventDefault();
  const res = await fetch('/api/login', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(Object.fromEntries(new FormData(event.target))),
  });
  if (res.ok) refresh();
  else $('msg').textContent = (await res.json()).error;
};

refresh();
setInterval(refresh, 10000);
