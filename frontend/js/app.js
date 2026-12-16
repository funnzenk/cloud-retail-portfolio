document.addEventListener('DOMContentLoaded', () => {
  const filterButtons = document.querySelectorAll('.filter-btn');
  const searchInput = document.getElementById('search-input');
  const productCards = document.querySelectorAll('.product-card');

  let activeCategory = 'all items';

  function filterProducts() {
    const searchTerm = searchInput ? searchInput.value.trim().toLowerCase() : '';

    productCards.forEach((card) => {
      const categoryEl = card.querySelector('.product-category');
      const titleEl = card.querySelector('.product-title');
      const skuEl = card.querySelector('.product-sku');

      const category = categoryEl ? categoryEl.textContent.trim().toLowerCase() : '';
      const title = titleEl ? titleEl.textContent.trim().toLowerCase() : '';
      const sku = skuEl ? skuEl.textContent.trim().toLowerCase() : '';

      const matchesCategory =
        activeCategory === 'all items' || category === activeCategory;
      const matchesSearch =
        !searchTerm || title.includes(searchTerm) || sku.includes(searchTerm);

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
});
