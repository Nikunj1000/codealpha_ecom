function qs(sel){return document.querySelector(sel)}
function qsa(sel){return document.querySelectorAll(sel)}
const CART_KEY='ecom_cart_v1'
function readCart(){return JSON.parse(localStorage.getItem(CART_KEY)||'[]')}
function writeCart(c){localStorage.setItem(CART_KEY,JSON.stringify(c));updateCount()}
function updateCount(){qs('#cart-count').textContent=readCart().reduce((s,i)=>s+i.quantity,0)}
function renderCart(){const items=readCart();const wrap=qs('#cart-items');wrap.innerHTML='';items.forEach(it=>{const div=document.createElement('div');div.textContent=`${it.title} x ${it.quantity}`;wrap.appendChild(div)})}
document.addEventListener('click',e=>{
  if(e.target.matches('.add-btn')||e.target.id==='add-to-cart'){
    const id=e.target.dataset.id;const title=e.target.dataset.title||(e.target.closest('.card')?e.target.closest('.card').querySelector('h3').textContent:qs('h2').textContent)
    const qty=(qs('#qty')?parseInt(qs('#qty').value,10):1)||1
    const items=readCart();
    const existing=items.find(x=>x.product==id)
    if(existing){existing.quantity+=qty}else{items.push({product:id,title:title,quantity:qty})}
    writeCart(items);renderCart();
  }
  if(e.target.id==='cart-link'){e.preventDefault();qs('#cart-modal').classList.toggle('hidden');renderCart()}
  if(e.target.id==='close-cart'){qs('#cart-modal').classList.add('hidden')}
  if(e.target.id==='checkout-btn'){
    const items=readCart().map(i=>({product:i.product,quantity:i.quantity}));
    fetch('/api/create-order/',{method:'POST',headers:{'Content-Type':'application/json','X-CSRFToken':getCookie('csrftoken')},body:JSON.stringify({items})})
      .then(r=>r.json())
      .then(d=>{
        if(d.error){alert(d.error);return}
        localStorage.removeItem(CART_KEY);
        updateCount();
        renderCart();
        qs('#cart-modal').classList.add('hidden');
        alert('Order placed: '+d.order_id);
      })
  }
})
function getCookie(name){const v=document.cookie.match('(^|;)\\s*'+name+'\\s*=\\s*([^;]+)');return v?v.pop():''}
updateCount();
