# Quick Start Guide - Supermarket Billing System

## Installation & Setup

### Prerequisites
- Python 3.7+
- pip (Python package manager)

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Run the Application
```bash
python app.py
```

The application will start at: `http://localhost:5000`

---

## Quick Access

### For Staff (Billing)
1. **URL**: `http://localhost:5000/login`
2. **Credentials**: 
   - Username: `staff1` | Password: `1234`
   - Username: `staff2` | Password: `5678`
   - Username: `staff3` | Password: `9012`
3. **Actions**: Bill customers and manage sales

### For Admin
1. **URL**: `http://localhost:5000/admin-login`
2. **Credentials**:
   - Username: `admin` | Password: `admin123`
3. **Actions**: Manage products, inventory, and view analytics

---

## Workflow

### Billing Process (Staff)

```
1. Login → 2. Select Category → 3. Add Products → 4. Review Cart → 5. Payment → 6. Receipt
```

**Detailed Steps:**
1. Login with staff credentials
2. Choose product category from dropdown (or "All Products")
3. Click product → Enter quantity → Add to Cart
4. Review cart and category-wise summary
5. Click "Proceed to Payment"
6. Select payment method (Cash/UPI/Card)
7. Complete payment
8. View and print receipt

### Admin Operations (Admin)

**Add Product:**
1. Go to Products tab
2. Fill in product details
3. Select category
4. Click "Add Product"

**Edit Product:**
1. Find product in list
2. Click "Edit"
3. Modify details
4. Save changes

**Update Stock:**
1. Go to Inventory tab
2. Click "Update Stock" for any product
3. Enter new stock quantity
4. Confirm update

**View Analytics:**
1. Go to Analytics tab
2. See dashboard statistics
3. View category-wise breakdown

---

## Product Categories

The system comes with 4 default categories:

| Category | Items |
|----------|-------|
| 🥬 Vegetables | Tomato, Onion, Potato, Carrot, etc. |
| 🍎 Fruits | Apple, Banana, Orange, Mango, etc. |
| 🛒 Groceries | Rice, Flour, Sugar, Salt, Oil, Tea |
| 🥛 Dairy Products | Milk, Yogurt, Cheese, Butter, Paneer |

---

## Key Features

### 1. Category Filter
- Quickly find products by category
- "All Products" option for browsing everything

### 2. Category Summary
- In billing: See total per category
- In payment: Category breakdown before paying
- In receipt: Full category-wise summary

### 3. Smart Inventory
- Auto-updates when items are sold
- Low stock warnings (< 10 items)
- Manual stock adjustment option

### 4. Admin Dashboard
- Real-time product statistics
- Inventory value calculation
- Low stock alerts
- Category performance metrics

---

## Common Tasks

### How to Add a New Product?
1. Login to Admin Panel
2. Go to "Products Management" tab
3. Fill form with:
   - Product Name
   - Category (dropdown)
   - Price (₹)
   - Stock Quantity
   - Unit (kg/liter/piece)
   - Image URL (optional)
4. Click "Add Product"

### How to Update Stock?
- **Auto**: System updates when items are billed
- **Manual**: Admin → Inventory tab → Update Stock button

### How to View Sales Report?
1. Check Analytics tab in Admin Panel
2. See category-wise product count
3. View inventory value by category
4. Check low stock items

### How to Change Password?
Edit in `app.py`:
```python
STAFF_CREDENTIALS = {"username": "new_password"}
ADMIN_CREDENTIALS = {"admin": "new_password"}
```

---

## Keyboard Shortcuts

| Action | Shortcut |
|--------|----------|
| Print Receipt | Ctrl+P |
| Logout | Click Logout button |
| Clear Cart | Click Clear Cart button |

---

## Troubleshooting

### Issue: Products not showing
**Solution:**
- Refresh the page (F5)
- Check categories dropdown
- Verify products.json has category field

### Issue: Cannot login
**Solution:**
- Check username and password
- Verify credentials in app.py
- Clear browser cookies

### Issue: Stock not updating
**Solution:**
- Check internet connection
- Verify Flask server is running
- Check browser console for errors

### Issue: Admin panel blank
**Solution:**
- Login again
- Clear browser cache
- Check JavaScript is enabled
- Verify admin.js is loaded

---

## Sample Data

The system comes pre-loaded with sample products:

**Vegetables (12 items)**
- Tomato, Onion, Potato, Carrot, Cucumber, Broccoli, etc.

**Fruits (6 items)**
- Apple, Banana, Orange, Mango, Grapes, Strawberry

**Groceries (6 items)**
- Rice, Wheat Flour, Sugar, Salt, Oil, Tea

**Dairy Products (5 items)**
- Milk, Yogurt, Cheese, Butter, Paneer

---

## File Structure Explained

```
data/
├── products.json          ← Product database
└── bills/                 ← Generated receipts
    └── bill_*.json        ← Individual bill files

static/
├── css/
│   └── main.css          ← Styling
└── js/
    ├── cart.js           ← Cart logic
    └── admin.js          ← Admin functionality

templates/
├── billing.html          ← Billing page
├── admin.html            ← Admin panel
├── payment.html          ← Payment page
└── receipt.html          ← Receipt page
```

---

## Tips for Best Performance

1. **Clear Browser Cache**: Helps with loading latest styles
2. **Use Modern Browser**: Chrome, Firefox, Safari, Edge
3. **Regular Backups**: Backup `data/bills/` folder
4. **Update Stock**: Keep inventory accurate
5. **Monitor Alerts**: Check low stock warnings regularly

---

## What's Different from v1.0?

| Aspect | v1.0 | v2.0 |
|--------|------|------|
| Categories | 1 | 4+ |
| Admin Panel | ❌ | ✅ |
| Bulk Operations | ❌ | ✅ |
| Analytics | ❌ | ✅ |
| Category Filter | ❌ | ✅ |
| Stock Management | Manual | Auto+Manual |

---

## Getting Help

1. **Check UPGRADE_GUIDE.md** for detailed documentation
2. **Review app.py** for API endpoints
3. **Browser Console** (F12) shows JavaScript errors
4. **Check Flask terminal** for server errors

---

## Next Steps

1. ✅ Install and run the system
2. ✅ Login as admin and explore features
3. ✅ Add some sample products
4. ✅ Try a test billing transaction
5. ✅ View analytics dashboard
6. ✅ Generate and print a receipt

---

**Enjoy your upgraded Supermarket Billing System! 🎉**