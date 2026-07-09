// ElectroCart Frontend Application

const API_BASE_URL = 'http://localhost:5000/api';

// Initialize app
document.addEventListener('DOMContentLoaded', () => {
    loadProducts();
    loadCart();
});

// Load products from API
async function loadProducts() {
    try {
        const response = await fetch(`${API_BASE_URL}/products`);
        const products = await response.json();
        displayProducts(products);
    } catch (error) {
        console.error('Error loading products:', error);
    }
}

// Display products
function displayProducts(products) {
    const productList = document.getElementById('product-list');
    productList.innerHTML = '';
    
    products.forEach(product => {
        const productCard = document.createElement('div');
        productCard.className = 'product-card';
        productCard.innerHTML = `
            <h3>${product.name}</h3>
            <p>${product.description}</p>
            <p class="price">$${product.price}</p>
            <button onclick="addToCart(${product.id})">Add to Cart</button>
        `;
        productList.appendChild(productCard);
    });
}

// Load cart
async function loadCart() {
    const userId = localStorage.getItem('userId') || 'guest';
    try {
        const response = await fetch(`${API_BASE_URL}/cart/${userId}`);
        const cartItems = await response.json();
        displayCart(cartItems);
    } catch (error) {
        console.error('Error loading cart:', error);
    }
}

// Display cart
function displayCart(items) {
    const cartDiv = document.getElementById('cart-items');
    cartDiv.innerHTML = '';
    let total = 0;
    
    items.forEach(item => {
        total += item.price * item.quantity;
        const cartItem = document.createElement('div');
        cartItem.className = 'cart-item';
        cartItem.innerHTML = `
            <span>${item.name}</span>
            <span>Qty: ${item.quantity}</span>
            <span>$${(item.price * item.quantity).toFixed(2)}</span>
        `;
        cartDiv.appendChild(cartItem);
    });
    
    document.getElementById('cart-total').textContent = `Total: $${total.toFixed(2)}`;
}

// Add to cart
async function addToCart(productId) {
    const userId = localStorage.getItem('userId') || 'guest';
    try {
        const response = await fetch(`${API_BASE_URL}/cart`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                user_id: userId,
                product_id: productId,
                quantity: 1
            })
        });
        const result = await response.json();
        if (result.success) {
            loadCart();
            alert('Item added to cart!');
        }
    } catch (error) {
        console.error('Error adding to cart:', error);
    }
}

// Checkout
document.getElementById('checkout-btn')?.addEventListener('click', async () => {
    const userId = localStorage.getItem('userId') || 'guest';
    try {
        const response = await fetch(`${API_BASE_URL}/checkout`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                user_id: userId,
                cart_items: []
            })
        });
        const result = await response.json();
        if (result.success) {
            alert('Order placed successfully!');
            loadCart();
        }
    } catch (error) {
        console.error('Error during checkout:', error);
    }
});
