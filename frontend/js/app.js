document.addEventListener('DOMContentLoaded', () => {
  const filterButtons = document.querySelectorAll('.filter-btn');
  const searchInput = document.getElementById('search-input');
  const productCards = document.querySelectorAll('.product-card');
  const cartCountEl = document.getElementById('cart-count');
  const cartBtn = document.querySelector('.cart-btn');
  const addToCartButtons = document.querySelectorAll('.add-to-cart-btn');

  let activeCategory = 'all items';
  let cart = JSON.parse(localStorage.getItem('lansingTechCart')) || [];

  function saveCart() {
    localStorage.setItem('lansingTechCart', JSON.stringify(cart));
  }

  function updateCartCount() {
    if (!cartCountEl) return;
    const totalItems = cart.reduce((sum, item) => sum + item.quantity, 0);
    cartCountEl.textContent = totalItems;
  }

  function filterProducts() {
    const searchTerm = searchInput ? searchInput.value.trim().toLowerCase() : '';
    productCards.forEach((card) => {
      const category = card.querySelector('.product-category')?.textContent.trim().toLowerCase() || '';
      const title = card.querySelector('.product-title')?.textContent.trim().toLowerCase() || '';
      const sku = card.querySelector('.product-sku')?.textContent.trim().toLowerCase() || '';

      const matchesCategory = activeCategory === 'all items' || category === activeCategory;
      const matchesSearch = !searchTerm || title.includes(searchTerm) || sku.includes(searchTerm);
      card.style.display = matchesCategory && matchesSearch ? '' : 'none';
    });
  }

  filterButtons.forEach((button) => {
    button.addEventListener('click', () => {
      filterButtons.forEach((btn) => btn.classList.remove('active'));
      button.classList.add('active');
      activeCategory = button.textContent.trim().toLowerCase();
      filterProducts();
    });
  });

  if (searchInput) {
    searchInput.addEventListener('input', filterProducts);
  }

  addToCartButtons.forEach((button) => {
    button.addEventListener('click', () => {
      if (button.disabled) return;
      const card = button.closest('.product-card');
      const title = card.querySelector('.product-title').textContent.trim();
      const sku = card.querySelector('.product-sku').textContent.replace('SKU:', '').trim();
      const price = parseFloat(card.querySelector('.product-price').textContent.replace('$', '').trim());

      const existing = cart.find((item) => item.sku === sku);
      if (existing) {
        existing.quantity += 1;
      } else {
        cart.push({ sku, title, price, quantity: 1 });
      }

      saveCart();
      updateCartCount();

      const originalText = button.textContent;
      button.textContent = 'Added!';
      setTimeout(() => {
        button.textContent = originalText;
      }, 800);
    });
  });

  if (cartBtn) {
    cartBtn.addEventListener('click', () => {
      const existingModal = document.getElementById('cart-modal');
      if (existingModal) existingModal.remove();

      const subtotal = cart.reduce((sum, item) => sum + item.price * item.quantity, 0);
      const modal = document.createElement('div');
      modal.id = 'cart-modal';
      modal.style.cssText =
        'position:fixed;inset:0;background:rgba(0,0,0,0.6);display:flex;align-items:center;justify-content:center;z-index:1000;padding:1rem;';

      const itemsHtml =
        cart.length === 0
          ? '<p style="margin:1rem 0;color:#64748b;">Your cart is currently empty.</p>'
          : cart
              .map(
                (item, index) => `
                <div style="display:flex;justify-content:space-between;align-items:center;padding:0.75rem 0;border-bottom:1px solid #e2e8f0;gap:1rem;">
                  <div>
                    <strong style="display:block;">${item.title}</strong>
                    <small style="color:#64748b;">${item.sku} &bull; $${item.price.toFixed(2)} &times; ${item.quantity}</small>
                  </div>
                  <div style="display:flex;align-items:center;gap:0.5rem;">
                    <span>$${(item.price * item.quantity).toFixed(2)}</span>
                    <button type="button" data-remove="${index}" style="background:#ef4444;color:#fff;border:none;border-radius:4px;padding:0.25rem 0.5rem;cursor:pointer;">&times;</button>
                  </div>
                </div>`
              )
              .join('');

      modal.innerHTML = `
        <div style="background:#fff;color:#0f172a;max-width:480px;width:100%;border-radius:8px;padding:1.5rem;box-shadow:0 10px 25px rgba(0,0,0,0.2);">
          <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:1rem;">
            <h2 style="margin:0;font-size:1.25rem;">Shopping Cart</h2>
            <button type="button" id="close-cart-modal" style="background:none;border:none;font-size:1.5rem;cursor:pointer;">&times;</button>
          </div>
          <div>${itemsHtml}</div>
          <div style="display:flex;justify-content:space-between;align-items:center;margin-top:1.25rem;font-weight:700;font-size:1.1rem;">
            <span>Subtotal</span>
            <span>$${subtotal.toFixed(2)}</span>
          </div>
          <div style="display:flex;justify-content:flex-end;gap:0.75rem;margin-top:1.25rem;">
            ${cart.length > 0 ? '<button type="button" id="clear-cart-btn" style="background:#e2e8f0;color:#0f172a;border:none;border-radius:6px;padding:0.5rem 1rem;cursor:pointer;">Clear Cart</button>' : ''}
            <button type="button" id="close-cart-footer" style="background:#2563eb;color:#fff;border:none;border-radius:6px;padding:0.5rem 1rem;cursor:pointer;">Continue Shopping</button>
          </div>
        </div>
      `;

      document.body.appendChild(modal);
      modal.querySelector('#close-cart-modal').addEventListener('click', () => modal.remove());
      modal.querySelector('#close-cart-footer').addEventListener('click', () => modal.remove());
      modal.addEventListener('click', (e) => {
        if (e.target === modal) modal.remove();
      });

      const clearBtn = modal.querySelector('#clear-cart-btn');
      if (clearBtn) {
        clearBtn.addEventListener('click', () => {
          cart = [];
          saveCart();
          updateCartCount();
          modal.remove();
        });
      }

      modal.querySelectorAll('[data-remove]').forEach((btn) => {
        btn.addEventListener('click', () => {
          cart.splice(parseInt(btn.getAttribute('data-remove'), 10), 1);
          saveCart();
          updateCartCount();
          cartBtn.click();
        });
      });
    });
  }

  updateCartCount();
});
});
