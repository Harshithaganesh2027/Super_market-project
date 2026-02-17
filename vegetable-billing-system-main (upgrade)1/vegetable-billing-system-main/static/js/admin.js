/**
 * Admin Panel JavaScript
 * Manages product CRUD operations and inventory
 */

let allProducts = [];

// Tab switching
document.querySelectorAll('.admin-tab-btn').forEach(btn => {
    btn.addEventListener('click', function() {
        const tabName = this.getAttribute('data-tab');
        switchTab(tabName);
    });
});

function switchTab(tabName) {
    // Hide all tabs
    document.querySelectorAll('.tab-content').forEach(tab => {
        tab.classList.remove('active');
    });
    
    // Remove active class from all buttons
    document.querySelectorAll('.admin-tab-btn').forEach(btn => {
        btn.classList.remove('active');
    });
    
    // Show selected tab
    document.getElementById(tabName).classList.add('active');
    event.target.classList.add('active');
    
    // Load data for specific tab
    if (tabName === 'analytics') {
        loadAnalytics();
    } else if (tabName === 'inventory') {
        loadInventory();
    }
}

// Load products on page load
document.addEventListener('DOMContentLoaded', function() {
    loadAllProducts();
});

// Load all products
function loadAllProducts() {
    fetch('/api/admin/products', {
        headers: {
            'Accept': 'application/json'
        }
    })
    .then(response => response.json())
    .then(data => {
        allProducts = data;
        displayProductsTable();
        loadInventory();
    })
    .catch(error => {
        console.error('Error loading products:', error);
        showError('Failed to load products');
    });
}

// Display products in table
function displayProductsTable() {
    const tbody = document.getElementById('productsList');
    const filterCategory = document.getElementById('filterCategory').value;
    
    let filteredProducts = allProducts;
    if (filterCategory) {
        filteredProducts = allProducts.filter(p => p.category === filterCategory);
    }
    
    if (filteredProducts.length === 0) {
        tbody.innerHTML = '<tr><td colspan="7" style="text-align: center; color: #999;">No products found</td></tr>';
        return;
    }
    
    tbody.innerHTML = filteredProducts.map(product => `
        <tr>
            <td>${product.id}</td>
            <td>${product.name}</td>
            <td>${product.category.replace('_', ' ')}</td>
            <td>₹${product.price}</td>
            <td>${product.stock}</td>
            <td>${product.unit}</td>
            <td>
                <div class="product-actions">
                    <button class="btn-edit" onclick="openEditModal(${product.id})">Edit</button>
                    <button class="btn-stock" onclick="openStockModal(${product.id})">Stock</button>
                    <button class="btn-delete" onclick="deleteProduct(${product.id})">Delete</button>
                </div>
            </td>
        </tr>
    `).join('');
}

// Load inventory
function loadInventory() {
    const tbody = document.getElementById('inventoryList');
    
    if (allProducts.length === 0) {
        tbody.innerHTML = '<tr><td colspan="5" style="text-align: center; color: #999;">No products found</td></tr>';
        return;
    }
    
    tbody.innerHTML = allProducts.map(product => `
        <tr>
            <td>${product.name}</td>
            <td>${product.category.replace('_', ' ')}</td>
            <td>
                <strong>${product.stock}</strong> ${product.unit}
                ${product.stock < 10 ? '<span style="color: #f39c12; margin-left: 5px;">⚠️ Low Stock</span>' : ''}
            </td>
            <td>${product.unit}</td>
            <td>
                <button class="btn-stock" onclick="openStockModal(${product.id})">Update Stock</button>
            </td>
        </tr>
    `).join('');
}

// Load analytics
function loadAnalytics() {
    if (allProducts.length === 0) return;
    
    // Calculate stats
    const totalProducts = allProducts.length;
    const categories = [...new Set(allProducts.map(p => p.category))];
    const totalCategories = categories.length;
    const lowStockItems = allProducts.filter(p => p.stock < 10).length;
    const inventoryValue = allProducts.reduce((sum, p) => sum + (p.price * p.stock), 0);
    
    document.getElementById('totalProducts').textContent = totalProducts;
    document.getElementById('totalCategories').textContent = totalCategories;
    document.getElementById('lowStockItems').textContent = lowStockItems;
    document.getElementById('inventoryValue').textContent = '₹' + inventoryValue.toLocaleString('en-IN', {maximumFractionDigits: 2});
    
    // Category-wise stats
    const categoryStats = {};
    allProducts.forEach(product => {
        const cat = product.category;
        if (!categoryStats[cat]) {
            categoryStats[cat] = {
                count: 0,
                stock: 0,
                value: 0
            };
        }
        categoryStats[cat].count++;
        categoryStats[cat].stock += product.stock;
        categoryStats[cat].value += product.price * product.stock;
    });
    
    const tbody = document.getElementById('categoryStats');
    tbody.innerHTML = Object.keys(categoryStats).sort().map(cat => `
        <tr>
            <td><strong>${cat.replace('_', ' ')}</strong></td>
            <td>${categoryStats[cat].count}</td>
            <td>${categoryStats[cat].stock}</td>
            <td>₹${categoryStats[cat].value.toFixed(2)}</td>
        </tr>
    `).join('');
}

// Add new product
document.getElementById('addProductForm').addEventListener('submit', async function(e) {
    e.preventDefault();
    
    const formData = {
        name: document.getElementById('productName').value,
        category: document.getElementById('productCategory').value,
        price: document.getElementById('productPrice').value,
        stock: document.getElementById('productStock').value,
        unit: document.getElementById('productUnit').value,
        image: document.getElementById('productImage').value
    };
    
    try {
        const response = await fetch('/api/admin/product', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify(formData)
        });
        
        const data = await response.json();
        
        if (response.ok) {
            showSuccess('Product added successfully!');
            document.getElementById('addProductForm').reset();
            loadAllProducts();
        } else {
            showError(data.message || 'Failed to add product');
        }
    } catch (error) {
        console.error('Error:', error);
        showError('An error occurred while adding the product');
    }
});

// Open edit modal
function openEditModal(productId) {
    const product = allProducts.find(p => p.id === productId);
    if (!product) return;
    
    document.getElementById('editProductId').value = product.id;
    document.getElementById('editName').value = product.name;
    document.getElementById('editCategory').value = product.category;
    document.getElementById('editPrice').value = product.price;
    document.getElementById('editStock').value = product.stock;
    document.getElementById('editUnit').value = product.unit;
    
    document.getElementById('editModal').classList.add('show');
}

// Close edit modal
function closeEditModal() {
    document.getElementById('editModal').classList.remove('show');
}

// Save product edits
document.getElementById('editProductForm').addEventListener('submit', async function(e) {
    e.preventDefault();
    
    const productId = document.getElementById('editProductId').value;
    const formData = {
        name: document.getElementById('editName').value,
        category: document.getElementById('editCategory').value,
        price: document.getElementById('editPrice').value,
        stock: document.getElementById('editStock').value,
        unit: document.getElementById('editUnit').value
    };
    
    try {
        const response = await fetch(`/api/admin/product/${productId}`, {
            method: 'PUT',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify(formData)
        });
        
        const data = await response.json();
        
        if (response.ok) {
            showSuccess('Product updated successfully!');
            closeEditModal();
            loadAllProducts();
        } else {
            showError(data.message || 'Failed to update product');
        }
    } catch (error) {
        console.error('Error:', error);
        showError('An error occurred while updating the product');
    }
});

// Delete product
function deleteProduct(productId) {
    if (!confirm('Are you sure you want to delete this product?')) return;
    
    fetch(`/api/admin/product/${productId}`, {
        method: 'DELETE'
    })
    .then(response => response.json())
    .then(data => {
        if (data.success) {
            showSuccess('Product deleted successfully!');
            loadAllProducts();
        } else {
            showError('Failed to delete product');
        }
    })
    .catch(error => {
        console.error('Error:', error);
        showError('An error occurred while deleting the product');
    });
}

// Open stock update modal
function openStockModal(productId) {
    const product = allProducts.find(p => p.id === productId);
    if (!product) return;
    
    document.getElementById('stockProductId').value = product.id;
    document.getElementById('stockProductName').value = product.name;
    document.getElementById('newStock').value = product.stock;
    
    document.getElementById('stockModal').classList.add('show');
}

// Close stock modal
function closeStockModal() {
    document.getElementById('stockModal').classList.remove('show');
}

// Update stock
document.getElementById('updateStockForm').addEventListener('submit', async function(e) {
    e.preventDefault();
    
    const productId = document.getElementById('stockProductId').value;
    const newStock = document.getElementById('newStock').value;
    
    try {
        const response = await fetch(`/api/admin/stock/${productId}`, {
            method: 'PUT',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({stock: newStock})
        });
        
        const data = await response.json();
        
        if (response.ok) {
            showSuccess('Stock updated successfully!');
            closeStockModal();
            loadAllProducts();
        } else {
            showError(data.message || 'Failed to update stock');
        }
    } catch (error) {
        console.error('Error:', error);
        showError('An error occurred while updating stock');
    }
});

// Filter products by category
document.getElementById('filterCategory').addEventListener('change', function() {
    displayProductsTable();
});

// Show success message
function showSuccess(message) {
    const el = document.getElementById('successMessage');
    el.textContent = message;
    el.style.display = 'block';
    setTimeout(() => {
        el.style.display = 'none';
    }, 3000);
}

// Show error message
function showError(message) {
    const el = document.getElementById('errorMessage');
    el.textContent = message;
    el.style.display = 'block';
    setTimeout(() => {
        el.style.display = 'none';
    }, 3000);
}