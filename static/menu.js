const cart = new Map();
const $ = (id) => document.getElementById(id);
let dishes = [], categories = [], active = 'Усі', query = '';

async function loadMenu() {
  const data = await (await fetch('/api/menu')).json();
  dishes = data.dishes;
  categories = data.categories.filter((c) => dishes.some((d) => d.category === c));
  $('f-count').textContent = dishes.length;
  $('f-cat').textContent = categories.length;
  $('f-min').textContent = Math.min(...dishes.map((d) => d.price));
  $('tabs').innerHTML = '';
  for (const name of ['Усі', ...categories]) {
    const tab = document.createElement('button');
    tab.textContent = name;
    tab.className = 'tab';
    tab.onclick = () => { active = name; renderMenu(); };
    $('tabs').append(tab);
  }
  renderMenu();
}

function dishCard(dish) {
  const card = document.createElement('article');
  card.className = 'dish';
  const badge = dish.badge ? `<span class="badge ${dish.badge === 'Вегетаріанське' ? 'veg' : ''}">${dish.badge}</span>` : '';
  card.innerHTML = `<div class="pic">
      <img src="/static/img/photos/${dish.image}.jpg" alt="${dish.name}" loading="lazy"
           onerror="this.onerror=null;this.src='/static/img/${dish.image}.svg'">${badge}</div>
    <div class="info"><h3>${dish.name}</h3>
      <p class="meta">${dish.weight} г · ${dish.calories} ккал</p>
      <p class="comp">${dish.composition}</p>
      <div class="buy"><span class="price">${dish.price} <small>грн</small></span><button>Додати</button></div></div>`;
  card.querySelector('button').onclick = () => change(dish, 1);
  return card;
}

function renderMenu() {
  for (const tab of $('tabs').children) tab.classList.toggle('on', tab.textContent === active);
  const q = query.trim().toLowerCase();
  const match = (d) => !q || (d.name + ' ' + d.composition).toLowerCase().includes(q);
  $('menu').innerHTML = '';
  const groups = active === 'Усі' ? categories : [active];
  for (const cat of groups) {
    const list = dishes.filter((d) => d.category === cat && match(d));
    if (!list.length) continue;
    const title = document.createElement('h2');
    title.className = 'cat';
    title.textContent = cat;
    $('menu').append(title);
    for (const dish of list) $('menu').append(dishCard(dish));
  }
  if (!$('menu').children.length) $('menu').innerHTML = '<p class="none">Нічого не знайдено</p>';
}

function change(dish, delta) {
  const line = cart.get(dish.id) || { ...dish, qty: 0 };
  line.qty += delta;
  if (line.qty <= 0) cart.delete(dish.id);
  else cart.set(dish.id, line);
  renderCart();
}

function renderCart() {
  $('cart').innerHTML = '';
  let total = 0, kcal = 0;
  for (const line of cart.values()) {
    total += line.qty * line.price;
    kcal += line.qty * line.calories;
    const li = document.createElement('li');
    li.innerHTML = `<span>${line.name}<small>${line.qty * line.price} грн</small></span>
      <span class="qty"><button>−</button><b>${line.qty}</b><button>+</button></span>`;
    const [minus, plus] = li.querySelectorAll('button');
    minus.onclick = () => change(line, -1);
    plus.onclick = () => change(line, 1);
    $('cart').append(li);
  }
  if (!cart.size) $('cart').innerHTML = '<li class="empty">Кошик порожній</li>';
  $('total').textContent = total;
  $('kcal').textContent = kcal;
}

$('search').oninput = (e) => { query = e.target.value; renderMenu(); };

$('send').onclick = async () => {
  const items = [...cart.values()].map(({ id, qty }) => ({ id, qty }));
  const res = await fetch('/api/orders', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ table: Number($('table').value), items }),
  });
  const data = await res.json();
  $('msg').className = res.ok ? 'ok' : 'bad';
  $('msg').textContent = res.ok ? `Замовлення №${data.id} прийнято` : data.error;
  if (res.ok) { cart.clear(); renderCart(); }
};

loadMenu();
