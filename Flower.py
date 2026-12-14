html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>🌸 Bloom & Petal · Flower Market</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
            font-family: 'Segoe UI', Roboto, 'Helvetica Neue', sans-serif;
        }

        body {
            background: #fef9f5;
            color: #2e241f;
            line-height: 1.5;
        }

        .app {
            max-width: 1400px;
            margin: 0 auto;
            padding: 1rem 2rem 3rem;
        }

        /* header & language */
        .top-bar {
            display: flex;
            justify-content: space-between;
            align-items: center;
            padding: 1rem 0;
            border-bottom: 2px solid #f0d9cc;
            flex-wrap: wrap;
            gap: 1rem;
        }

        .logo {
            font-size: 2rem;
            font-weight: 600;
            color: #8b5e4b;
            letter-spacing: 1px;
        }

        .logo span {
            color: #d88c9a;
        }

        .lang-selector {
            display: flex;
            gap: 0.5rem;
            background: #fff3ed;
            padding: 0.3rem 0.8rem;
            border-radius: 40px;
            box-shadow: 0 2px 6px rgba(0,0,0,0.05);
        }

        .lang-btn {
            background: transparent;
            border: none;
            padding: 0.4rem 0.8rem;
            border-radius: 30px;
            cursor: pointer;
            font-weight: 500;
            color: #5a3e33;
            transition: 0.2s;
        }

        .lang-btn.active {
            background: #d88c9a;
            color: white;
        }

        /* auth section */
        .auth-area {
            background: #fff9f4;
            border-radius: 20px;
            padding: 1.5rem 2rem;
            margin: 1.5rem 0;
            box-shadow: 0 8px 18px rgba(180, 120, 100, 0.08);
            display: flex;
            flex-wrap: wrap;
            align-items: center;
            justify-content: space-between;
            gap: 1rem;
        }

        .auth-info {
            font-weight: 500;
            font-size: 1.1rem;
        }

        .role-badge {
            background: #d88c9a;
            color: white;
            padding: 0.3rem 1rem;
            border-radius: 40px;
            font-size: 0.9rem;
            margin-left: 0.6rem;
        }

        .btn {
            background: #e3b7a0;
            border: none;
            border-radius: 40px;
            padding: 0.6rem 1.4rem;
            font-weight: 600;
            color: #2e241f;
            cursor: pointer;
            transition: 0.2s;
            box-shadow: 0 2px 6px rgba(0,0,0,0.05);
            font-size: 0.95rem;
        }

        .btn-primary {
            background: #b5836b;
            color: white;
        }

        .btn-primary:hover {
            background: #9b6c55;
        }

        .btn-outline {
            background: transparent;
            border: 2px solid #b5836b;
            color: #6b4d3c;
        }

        .btn-outline:hover {
            background: #f5e3da;
        }

        .btn-sm {
            padding: 0.35rem 0.9rem;
            font-size: 0.85rem;
        }

        /* main layout */
        .dashboard {
            display: grid;
            grid-template-columns: 1fr 1.2fr;
            gap: 2rem;
            margin-top: 2rem;
        }

        @media (max-width: 900px) {
            .dashboard {
                grid-template-columns: 1fr;
            }
        }

        .panel {
            background: white;
            border-radius: 28px;
            padding: 1.8rem 1.8rem 2rem;
            box-shadow: 0 12px 28px rgba(150, 100, 80, 0.08);
        }

        .panel h2 {
            font-size: 1.4rem;
            font-weight: 600;
            margin-bottom: 1.2rem;
            color: #5d3f32;
            border-left: 6px solid #d88c9a;
            padding-left: 1rem;
        }

        .product-grid {
            display: flex;
            flex-direction: column;
            gap: 1rem;
            max-height: 500px;
            overflow-y: auto;
            padding-right: 6px;
        }

        .product-card {
            background: #fefaf7;
            border-radius: 20px;
            padding: 1rem 1.2rem;
            display: flex;
            gap: 1rem;
            align-items: center;
            border: 1px solid #f0ddd2;
            transition: 0.2s;
        }

        .product-card:hover {
            border-color: #d88c9a;
        }

        .flower-img {
            width: 60px;
            height: 60px;
            border-radius: 50%;
            background: #f3e1d6;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 2rem;
            flex-shrink: 0;
        }

        .product-info {
            flex: 1;
        }

        .product-name {
            font-weight: 700;
            font-size: 1.1rem;
        }

        .product-meta {
            font-size: 0.8rem;
            color: #8a6e5d;
            display: flex;
            gap: 1rem;
            flex-wrap: wrap;
        }

        .product-price {
            font-weight: 700;
            color: #b35e4a;
            font-size: 1.1rem;
        }

        .stock-badge {
            font-size: 0.7rem;
            background: #e6d9d2;
            padding: 0.2rem 0.6rem;
            border-radius: 30px;
        }

        .admin-form {
            display: flex;
            flex-direction: column;
            gap: 0.8rem;
            margin-top: 1rem;
        }

        .admin-form input,
        .admin-form textarea,
        .admin-form select {
            padding: 0.7rem 1rem;
            border: 1px solid #e2cfc4;
            border-radius: 30px;
            font-size: 0.9rem;
            background: #fffbf9;
            outline: none;
            transition: 0.2s;
        }

        .admin-form input:focus,
        .admin-form textarea:focus {
            border-color: #b5836b;
            box-shadow: 0 0 0 3px rgba(181, 131, 107, 0.1);
        }

        .form-row {
            display: flex;
            gap: 0.8rem;
            flex-wrap: wrap;
        }

        .form-row > * {
            flex: 1;
            min-width: 120px;
        }

        .order-list {
            display: flex;
            flex-direction: column;
            gap: 1rem;
            max-height: 480px;
            overflow-y: auto;
            padding-right: 6px;
        }

        .order-card {
            background: #fff8f3;
            border-radius: 18px;
            padding: 1rem 1.2rem;
            border-left: 8px solid #d88c9a;
        }

        .order-header {
            display: flex;
            justify-content: space-between;
            font-weight: 600;
            margin-bottom: 0.4rem;
            flex-wrap: wrap;
        }

        .order-items {
            font-size: 0.9rem;
            color: #4b3a31;
            margin: 0.4rem 0;
        }

        .order-actions {
            display: flex;
            gap: 0.6rem;
            margin-top: 0.6rem;
            flex-wrap: wrap;
        }

        .rating-stars {
            color: #e6b422;
            font-size: 1.1rem;
            letter-spacing: 2px;
        }

        .hidden {
            display: none !important;
        }

        .guest-note {
            font-style: italic;
            color: #b5836b;
        }

        .modal-backdrop {
            position: fixed;
            top: 0; left: 0; width: 100%; height: 100%;
            background: rgba(0,0,0,0.3);
            display: flex;
            align-items: center;
            justify-content: center;
            z-index: 1000;
        }

        .modal {
            background: white;
            padding: 2rem 2.5rem;
            border-radius: 40px;
            max-width: 450px;
            width: 90%;
            box-shadow: 0 25px 50px rgba(0,0,0,0.2);
        }

        .modal input, .modal select {
            width: 100%;
            padding: 0.8rem;
            margin: 0.6rem 0;
            border-radius: 30px;
            border: 1px solid #ddd;
        }

        .flex-between {
            display: flex;
            justify-content: space-between;
            align-items: center;
        }

        .text-small {
            font-size: 0.8rem;
            color: #947b6b;
        }

        .rating-input {
            display: flex;
            gap: 6px;
            margin: 1rem 0;
            font-size: 2rem;
            cursor: pointer;
        }

        .rating-input span {
            color: #ccc;
            transition: 0.1s;
        }

        .rating-input span.active {
            color: #e6b422;
        }

        .notification {
            position: fixed;
            bottom: 30px;
            right: 30px;
            background: #5d3f32;
            color: white;
            padding: 0.8rem 1.8rem;
            border-radius: 60px;
            box-shadow: 0 10px 25px rgba(0,0,0,0.2);
            z-index: 2000;
        }
    </style>
</head>
<body>
<div class="app" id="app">
    <!-- top bar -->
    <div class="top-bar">
        <div class="logo">🌸 Bloom<span>&</span>Petal</div>
        <div class="lang-selector">
            <button class="lang-btn" data-lang="en">English</button>
            <button class="lang-btn" data-lang="ms">Malay</button>
            <button class="lang-btn" data-lang="zh">中文</button>
        </div>
    </div>

    <!-- auth / login area -->
    <div class="auth-area" id="authArea">
        <div class="auth-info" id="authInfo">Welcome, guest</div>
        <div>
            <button class="btn btn-outline" id="loginBtn">Login with Gmail</button>
            <button class="btn btn-outline" id="guestBtn">Continue as Guest</button>
            <button class="btn btn-primary hidden" id="logoutBtn">Logout</button>
        </div>
    </div>

    <!-- main dashboard -->
    <div class="dashboard" id="dashboard">
        <!-- LEFT PANEL: products (admin can add/edit, buyer views) -->
        <div class="panel">
            <h2 id="productsTitle">🌷 Our Flowers</h2>
            <div id="adminProductFormContainer" class="hidden">
                <div style="margin-bottom: 0.8rem; font-weight:600;" id="adminFormLabel">Add new flower</div>
                <div class="admin-form">
                    <input type="text" id="prodName" placeholder="Name">
                    <div class="form-row">
                        <input type="number" id="prodPrice" placeholder="Price ($)" step="0.01">
                        <input type="text" id="prodWeight" placeholder="Weight (g)">
                    </div>
                    <div class="form-row">
                        <input type="number" id="prodStock" placeholder="Stock">
                        <input type="text" id="prodUnstock" placeholder="Unstock (optional)">
                    </div>
                    <input type="text" id="prodImage" placeholder="Image emoji or URL (e.g. 🌹)">
                    <textarea id="prodDesc" placeholder="Description" rows="2"></textarea>
                    <input type="text" id="prodDetail" placeholder="Optional admin detail (e.g. seasonal)">
                    <button class="btn btn-primary" id="addProductBtn">Add product</button>
                    <button class="btn btn-outline btn-sm" id="cancelEditBtn">Cancel edit</button>
                </div>
            </div>
            <div class="product-grid" id="productList"></div>
        </div>

        <!-- RIGHT PANEL: orders / buyer actions -->
        <div class="panel">
            <h2 id="ordersTitle">📦 Orders</h2>
            <div id="buyerOrderFormContainer" class="hidden" style="margin-bottom:1.5rem;">
                <div style="font-weight:600; margin-bottom:0.5rem;">Create order request</div>
                <div class="admin-form">
                    <input type="text" id="orderBuyerName" placeholder="Your name" value="Guest">
                    <input type="text" id="orderFlower" placeholder="Flower name (or emoji)">
                    <input type="number" id="orderQty" placeholder="Quantity" value="1">
                    <button class="btn btn-primary" id="submitOrderBtn">Request order</button>
                </div>
            </div>
            <div class="order-list" id="orderList"></div>
        </div>
    </div>
</div>

<!-- simple notification -->
<div id="notif" class="notification hidden"></div>

<script>
    // ----------------------------------- DATA ------------------------------------
    let currentLang = 'en';
    let currentUser = { role: 'guest', name: 'Guest' }; // 'admin', 'buyer', 'guest'

    // translations
    const i18n = {
        en: {
            welcome: 'Welcome, ',
            guest: 'guest',
            login: 'Login with Gmail',
            guestBtn: 'Continue as Guest',
            logout: 'Logout',
            ourFlowers: '🌷 Our Flowers',
            orders: '📦 Orders',
            addProduct: 'Add product',
            cancelEdit: 'Cancel edit',
            addNewFlower: 'Add new flower',
            name: 'Name',
            price: 'Price',
            weight: 'Weight (g)',
            stock: 'Stock',
            unstock: 'Unstock',
            image: 'Image emoji',
            description: 'Description',
            optionalDetail: 'Optional admin detail',
            requestOrder: 'Request order',
            yourName: 'Your name',
            flowerName: 'Flower name',
            quantity: 'Quantity',
            approve: 'Approve',
            cancelOrder: 'Cancel order',
            complete: 'Complete',
            rate: 'Rate',
            save: 'Save',
            edit: 'Edit',
            delete: 'Delete',
            orderPlaced: 'Order placed',
            approved: 'Approved',
            completed: 'Completed',
            cancelled: 'Cancelled',
            pending: 'Pending',
            addressPlaceholder: 'Address / pickup note',
            delivery: 'Delivery',
            pickup: 'Pickup',
            deliveryFee: 'Delivery fee',
            submitAddress: 'Submit address',
            stars: 'stars',
            noOrders: 'No orders yet',
            noProducts: 'No flowers yet, admin can add.',
            admin: 'Admin',
            buyer: 'Buyer',
            guestRole: 'Guest',
            loginAsAdmin: 'Login as Admin (Gmail)',
            loginAsBuyer: 'Login as Buyer (Gmail)',
            notifProductAdded: 'Flower added!',
            notifOrderRequested: 'Order requested!',
            notifOrderApproved: 'Order approved, buyer can fill address.',
            notifOrderCancelled: 'Order cancelled.',
            notifOrderCompleted: 'Order marked completed. Buyer can rate.',
            notifRated: 'Thank you for rating!',
            notifAddressSaved: 'Address saved.',
            notifProductDeleted: 'Product removed.',
            gmailPrompt: 'Enter Gmail (admin@flower.com / buyer@flower.com)',
            adminEmail: 'admin@flower.com',
            buyerEmail: 'buyer@flower.com'
        },
        ms: {
            welcome: 'Selamat datang, ',
            guest: 'tetamu',
            login: 'Log masuk Gmail',
            guestBtn: 'Teruskan sebagai Tetamu',
            logout: 'Log keluar',
            ourFlowers: '🌷 Bunga Kami',
            orders: '📦 Pesanan',
            addProduct: 'Tambah produk',
            cancelEdit: 'Batal sunting',
            addNewFlower: 'Tambah bunga baru',
            name: 'Nama',
            price: 'Harga',
            weight: 'Berat (g)',
            stock: 'Stok',
            unstock: 'Tiada stok',
            image: 'Emoji gambar',
            description: 'Keterangan',
            optionalDetail: 'Butiran tambahan admin',
            requestOrder: 'Minta pesanan',
            yourName: 'Nama anda',
            flowerName: 'Nama bunga',
            quantity: 'Kuantiti',
            approve: 'Luluskan',
            cancelOrder: 'Batal pesanan',
            complete: 'Selesai',
            rate: 'Nilai',
            save: 'Simpan',
            edit: 'Sunting',
            delete: 'Hapus',
            orderPlaced: 'Pesanan dibuat',
            approved: 'Diluluskan',
            completed: 'Selesai',
            cancelled: 'Dibatalkan',
            pending: 'Menunggu',
            addressPlaceholder: 'Alamat / nota ambil sendiri',
            delivery: 'Penghantaran',
            pickup: 'Ambil sendiri',
            deliveryFee: 'Yuran penghantaran',
            submitAddress: 'Hantar alamat',
            stars: 'bintang',
            noOrders: 'Tiada pesanan',
            noProducts: 'Tiada bunga, admin boleh tambah.',
            admin: 'Admin',
            buyer: 'Pembeli',
            guestRole: 'Tetamu',
            loginAsAdmin: 'Log masuk Admin (Gmail)',
            loginAsBuyer: 'Log masuk Pembeli (Gmail)',
            notifProductAdded: 'Bunga ditambah!',
            notifOrderRequested: 'Pesanan diminta!',
            notifOrderApproved: 'Pesanan diluluskan, pembeli boleh isi alamat.',
            notifOrderCancelled: 'Pesanan dibatalkan.',
            notifOrderCompleted: 'Pesanan selesai. Pembeli boleh nilai.',
            notifRated: 'Terima kasih atas penilaian!',
            notifAddressSaved: 'Alamat disimpan.',
            notifProductDeleted: 'Produk dihapus.',
            gmailPrompt: 'Masukkan Gmail (admin@flower.com / buyer@flower.com)',
            adminEmail: 'admin@flower.com',
            buyerEmail: 'buyer@flower.com'
        },
        zh: {
            welcome: '欢迎，',
            guest: '访客',
            login: '使用Gmail登录',
            guestBtn: '以访客身份继续',
            logout: '登出',
            ourFlowers: '🌷 我们的鲜花',
            orders: '📦 订单',
            addProduct: '添加产品',
            cancelEdit: '取消编辑',
            addNewFlower: '添加新花',
            name: '名称',
            price: '价格',
            weight: '重量(克)',
            stock: '库存',
            unstock: '无库存',
            image: '图片表情',
            description: '描述',
            optionalDetail: '管理员可选详情',
            requestOrder: '请求订单',
            yourName: '您的姓名',
            flowerName: '鲜花名称',
            quantity: '数量',
            approve: '批准',
            cancelOrder: '取消订单',
            complete: '完成',
            rate: '评分',
            save: '保存',
            edit: '编辑',
            delete: '删除',
            orderPlaced: '已下单',
            approved: '已批准',
            completed: '已完成',
            cancelled: '已取消',
            pending: '待处理',
            addressPlaceholder: '地址/自取备注',
            delivery: '送货',
            pickup: '自取',
            deliveryFee: '送货费',
            submitAddress: '提交地址',
            stars: '星',
            noOrders: '暂无订单',
            noProducts: '暂无鲜花，管理员可添加。',
            admin: '管理员',
            buyer: '买家',
            guestRole: '访客',
            loginAsAdmin: '以管理员登录 (Gmail)',
            loginAsBuyer: '以买家登录 (Gmail)',
            notifProductAdded: '鲜花已添加！',
            notifOrderRequested: '订单已请求！',
            notifOrderApproved: '订单已批准，买家可填写地址。',
            notifOrderCancelled: '订单已取消。',
            notifOrderCompleted: '订单已完成，买家可评分。',
            notifRated: '感谢您的评分！',
            notifAddressSaved: '地址已保存。',
            notifProductDeleted: '产品已删除。',
            gmailPrompt: '输入Gmail (admin@flower.com / buyer@flower.com)',
            adminEmail: 'admin@flower.com',
            buyerEmail: 'buyer@flower.com'
        }
    };

    function t(key) {
        return i18n[currentLang][key] || key;
    }

    // ------------------------------- STATE --------------------------------------
    let products = [
        { id: 1, name: 'Red Rose', price: 12.99, weight: 150, stock: 20, unstock: 0, image: '🌹', description: 'Classic romantic rose', optionalDetail: 'Fresh from garden' },
        { id: 2, name: 'Yellow Tulip', price: 8.50, weight: 100, stock: 15, unstock: 2, image: '🌷', description: 'Bright and cheerful', optionalDetail: '' },
        { id: 3, name: 'White Lily', price: 15.00, weight: 200, stock: 8, unstock: 0, image: '🌼', description: 'Elegant lily', optionalDetail: 'Limited' }
    ];

    let orders = [
        { id: 101, buyer: 'Alice', flower: 'Red Rose', qty: 2, status: 'pending', address: '', delivery: false, deliveryFee: 0, rating: 0 }
    ];

    let editingProductId = null;

    // ------------------------------ RENDER --------------------------------------
    function renderAll() {
        renderAuth();
        renderProducts();
        renderOrders();
        updateLanguageUI();
    }

    function renderAuth() {
        const authInfo = document.getElementById('authInfo');
        const loginBtn = document.getElementById('loginBtn');
        const guestBtn = document.getElementById('guestBtn');
        const logoutBtn = document.getElementById('logoutBtn');
        const adminFormContainer = document.getElementById('adminProductFormContainer');
        const buyerFormContainer = document.getElementById('buyerOrderFormContainer');

        const roleName = currentUser.role === 'admin' ? t('admin') : (currentUser.role === 'buyer' ? t('buyer') : t('guestRole'));
        authInfo.innerHTML = `${t('welcome')} ${currentUser.name} <span class="role-badge">${roleName}</span>`;

        if (currentUser.role === 'guest') {
            loginBtn.classList.remove('hidden');
            guestBtn.classList.remove('hidden');
            logoutBtn.classList.add('hidden');
            adminFormContainer.classList.add('hidden');
            buyerFormContainer.classList.add('hidden');
        } else {
            loginBtn.classList.add('hidden');
            guestBtn.classList.add('hidden');
            logoutBtn.classList.remove('hidden');
            adminFormContainer.classList.toggle('hidden', currentUser.role !== 'admin');
            buyerFormContainer.classList.toggle('hidden', currentUser.role !== 'buyer');
        }
    }

    function renderProducts() {
        const container = document.getElementById('productList');
        if (!products.length) {
            container.innerHTML = `<div class="text-small">${t('noProducts')}</div>`;
            return;
        }
        container.innerHTML = products.map(p => `
            <div class="product-card">
                <div class="flower-img">${p.image || '🌸'}</div>
                <div class="product-info">
                    <div class="product-name">${p.name} <span class="stock-badge">${p.stock} in stock</span></div>
                    <div class="product-meta">${p.weight}g · ${p.description || ''}</div>
                    <div class="product-price">$${p.price.toFixed(2)}</div>
                </div>
                ${currentUser.role === 'admin' ? `
                <div style="display:flex; gap:6px;">
                    <button class="btn btn-sm btn-outline edit-prod" data-id="${p.id}">✏️</button>
                    <button class="btn btn-sm btn-outline del-prod" data-id="${p.id}">🗑️</button>
                </div>` : ''}
            </div>
        `).join('');

        // attach admin events
        if (currentUser.role === 'admin') {
            document.querySelectorAll('.edit-prod').forEach(btn => {
                btn.addEventListener('click', (e) => {
                    const id = Number(e.target.dataset.id);
                    editProduct(id);
                });
            });
            document.querySelectorAll('.del-prod').forEach(btn => {
                btn.addEventListener('click', (e) => {
                    const id = Number(e.target.dataset.id);
                    products = products.filter(p => p.id !== id);
                    showNotif(t('notifProductDeleted'));
                    renderProducts();
                });
            });
        }
    }

    function renderOrders() {
        const container = document.getElementById('orderList');
        if (!orders.length) {
            container.innerHTML = `<div class="text-small">${t('noOrders')}</div>`;
            return;
        }
        container.innerHTML = orders.map(o => {
            const statusKey = o.status;
            const statusText = t(statusKey) || o.status;
            const items = `${o.flower} x${o.qty}`;
            let actions = '';
            if (currentUser.role === 'admin') {
                if (o.status === 'pending') {
                    actions = `<button class="btn btn-sm approve-order" data-id="${o.id}">${t('approve')}</button>`;
                } else if (o.status === 'approved') {
                    actions = `<button class="btn btn-sm complete-order" data-id="${o.id}">${t('complete')}</button>`;
                }
                if (o.status !== 'cancelled' && o.status !== 'completed') {
                    actions += `<button class="btn btn-sm cancel-order" data-id="${o.id}">${t('cancelOrder')}</button>`;
                }
            } else if (currentUser.role === 'buyer') {
                if (o.status === 'approved' && o.buyer === currentUser.name) {
                    actions = `<button class="btn btn-sm address-order" data-id="${o.id}">${t('submitAddress')}</button>`;
                }
                if (o.status === 'completed' && o.rating === 0 && o.buyer === currentUser.name) {
                    actions = `<button class="btn btn-sm rate-order" data-id="${o.id}">${t('rate')} ★</button>`;
                }
            }
            const ratingStars = o.rating > 0 ? '★'.repeat(o.rating) + '☆'.repeat(5-o.rating) : '';
            return `
                <div class="order-card">
                    <div class="order-header">
                        <span>#${o.id} · ${o.buyer}</span>
                        <span style="color:#b35e4a;">${statusText}</span>
                    </div>
                    <div class="order-items">${items} ${o.address ? ' · ' + o.address : ''} ${o.delivery ? ' · 🚚 ' + t('delivery') + ' ($' + o.deliveryFee + ')' : ''}</div>
                    ${o.rating > 0 ? `<div class="rating-stars">${ratingStars}</div>` : ''}
                    <div class="order-actions">${actions}</div>
                </div>
            `;
        }).join('');

        // attach events
        document.querySelectorAll('.approve-order').forEach(btn => {
            btn.addEventListener('click', (e) => {
                const id = Number(e.target.dataset.id);
                const order = orders.find(o => o.id === id);
                if (order) { order.status = 'approved'; renderOrders(); showNotif(t('notifOrderApproved')); }
            });
        });
        document.querySelectorAll('.cancel-order').forEach(btn => {
            btn.addEventListener('click', (e) => {
                const id = Number(e.target.dataset.id);
                const order = orders.find(o => o.id === id);
                if (order) { order.status = 'cancelled'; renderOrders(); showNotif(t('notifOrderCancelled')); }
            });
        });
        document.querySelectorAll('.complete-order').forEach(btn => {
            btn.addEventListener('click', (e) => {
                const id = Number(e.target.dataset.id);
                const order = orders.find(o => o.id === id);
                if (order) { order.status = 'completed'; renderOrders(); showNotif(t('notifOrderCompleted')); }
            });
        });
        document.querySelectorAll('.address-order').forEach(btn => {
            btn.addEventListener('click', (e) => {
                const id = Number(e.target.dataset.id);
                openAddressModal(id);
            });
        });
        document.querySelectorAll('.rate-order').forEach(btn => {
            btn.addEventListener('click', (e) => {
                const id = Number(e.target.dataset.id);
                openRatingModal(id);
            });
        });
    }

    // ----------------------------- EDIT PRODUCT ---------------------------------
    function editProduct(id) {
        const p = products.find(p => p.id === id);
        if (!p) return;
        editingProductId = id;
        document.getElementById('prodName').value = p.name;
        document.getElementById('prodPrice').value = p.price;
        document.getElementById('prodWeight').value = p.weight;
        document.getElementById('prodStock').value = p.stock;
        document.getElementById('prodUnstock').value = p.unstock || 0;
        document.getElementById('prodImage').value = p.image;
        document.getElementById('prodDesc').value = p.description || '';
        document.getElementById('prodDetail').value = p.optionalDetail || '';
        document.getElementById('adminFormLabel').innerText = 'Edit flower';
        document.getElementById('addProductBtn').innerText = t('save');
        document.getElementById('adminProductFormContainer').classList.remove('hidden');
    }

    document.getElementById('cancelEditBtn').addEventListener('click', () => {
        editingProductId = null;
        document.getElementById('adminProductFormContainer').classList.add('hidden');
        document.getElementById('addProductBtn').innerText = t('addProduct');
        document.getElementById('adminFormLabel').innerText = t('addNewFlower');
        clearProductForm();
    });

    document.getElementById('addProductBtn').addEventListener('click', () => {
        const name = document.getElementById('prodName').value.trim();
        const price = parseFloat(document.getElementById('prodPrice').value);
        const weight = document.getElementById('prodWeight').value.trim();
        const stock = parseInt(document.getElementById('prodStock').value) || 0;
        const unstock = parseInt(document.getElementById('prodUnstock').value) || 0;
        const image = document.getElementById('prodImage').value.trim() || '🌸';
        const description = document.getElementById('prodDesc').value.trim();
        const optionalDetail = document.getElementById('prodDetail').value.trim();

        if (!name || isNaN(price)) { alert('Name and price required'); return; }

        if (editingProductId) {
            const p = products.find(p => p.id === editingProductId);
            if (p) {
                p.name = name; p.price = price; p.weight = weight; p.stock = stock; p.unstock = unstock;
                p.image = image; p.description = description; p.optionalDetail = optionalDetail;
            }
            editingProductId = null;
            showNotif(t('notifProductAdded'));
        } else {
            const newId = products.length ? Math.max(...products.map(p=>p.id)) + 1 : 1;
            products.push({ id: newId, name, price, weight, stock, unstock, image, description, optionalDetail });
            showNotif(t('notifProductAdded'));
        }
        renderProducts();
        clearProductForm();
        document.getElementById('adminProductFormContainer').classList.add('hidden');
        document.getElementById('addProductBtn').innerText = t('addProduct');
        document.getElementById('adminFormLabel').innerText = t('addNewFlower');
    });

    function clearProductForm() {
        document.getElementById('prodName').value = '';
        document.getElementById('prodPrice').value = '';
        document.getElementById('prodWeight').value = '';
        document.getElementById('prodStock').value = '';
        document.getElementById('prodUnstock').value = '';
        document.getElementById('prodImage').value = '';
        document.getElementById('prodDesc').value = '';
        document.getElementById('prodDetail').value = '';
    }

    // ----------------------------- BUYER ORDER ----------------------------------
    document.getElementById('submitOrderBtn').addEventListener('click', () => {
        const buyerName = document.getElementById('orderBuyerName').value.trim() || currentUser.name || 'Guest';
        const flower = document.getElementById('orderFlower').value.trim();
        const qty = parseInt(document.getElementById('orderQty').value) || 1;
        if (!flower) { alert('Flower name required'); return; }
        const newId = orders.length ? Math.max(...orders.map(o=>o.id)) + 1 : 200;
        orders.push({ id: newId, buyer: buyerName, flower, qty, status: 'pending', address: '', delivery: false, deliveryFee: 0, rating: 0 });
        renderOrders();
        showNotif(t('notifOrderRequested'));
        document.getElementById('orderFlower').value = '';
        document.getElementById('orderQty').value = 1;
    });

    // ---------------------------- MODALS ----------------------------------------
    function openAddressModal(orderId) {
        const order = orders.find(o => o.id === orderId);
        if (!order) return;
        const modal = document.createElement('div');
        modal.className = 'modal-backdrop';
        modal.innerHTML = `
            <div class="modal">
                <h3>${t('submitAddress')}</h3>
                <input type="text" id="addressInput" placeholder="${t('addressPlaceholder')}" value="${order.address}">
                <select id="deliverySelect">
                    <option value="pickup">${t('pickup')}</option>
                    <option value="delivery">${t('delivery')} (+$5)</option>
                </select>
                <div style="display:flex; gap:10px; margin-top:1rem;">
                    <button class="btn btn-primary" id="saveAddressBtn">${t('save')}</button>
                    <button class="btn btn-outline" id="closeModalBtn">Cancel</button>
                </div>
            </div>
        `;
        document.body.appendChild(modal);
        document.getElementById('closeModalBtn').onclick = () => modal.remove();
        document.getElementById('saveAddressBtn').onclick = () => {
            const addr = document.getElementById('addressInput').value.trim();
            const deliveryType = document.getElementById('deliverySelect').value;
            order.address = addr;
            order.delivery