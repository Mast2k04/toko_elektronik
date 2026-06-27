import streamlit as st

from modules.auth import (
    register_user,
    login_user,
    count_users
)

from modules.product import (
    add_product,
    get_products,
    delete_product,
    reduce_stock,
    count_products
)

from modules.transaction import (
    create_transaction,
    get_user_transactions,
    get_all_transactions,
    count_transactions,
    total_revenue
)

from modules.discount import (
    hitung_diskon
)

st.set_page_config(
    page_title="Toko Elektronik",
    layout="wide"
)

# =====================
# SESSION
# =====================

if "user" not in st.session_state:
    st.session_state.user = None

# =====================
# JIKA SUDAH LOGIN
# =====================

if st.session_state.user:

    user = st.session_state.user

    st.sidebar.success(
        f"Login sebagai {user['role']}"
    )

    menu = None

    # =====================
    # ADMIN MENU
    # =====================

    if user["role"] == "admin":

        menu = st.sidebar.radio(
            "Menu Admin",
            [
                "Dashboard",
                "Kelola Produk",
                "Lihat Transaksi"
            ]
        )

        if menu == "Dashboard":

            # st.title("Dashboard Admin")

            # st.write(
            #     f"Selamat datang Admin, {user['username']}"
            # )

            # st.info(
            #     "Kelola produk dan transaksi"
            # )
            st.title("Dashboard Admin")
            
            col1, col2, col3, col4 = st.columns(4)
            
            with col1:
                st.metric("Jumlah Produk", count_products())
            
            with col2:
                st.metric("Jumlah User", count_users())
            
            with col3:
                st.metric("Jumlah Transaksi", count_transactions())
            
            with col4:
                st.metric(
                    "Total Pendapatan",
                    f"Rp {total_revenue():,.0f}".replace(",", "."))
        
        elif menu == "Kelola Produk":
            st.title("Kelola Produk")
            
            tab1, tab2 = st.tabs(
                ["Tambah Produk", "Daftar Produk"]
                )
            # TAMBAH PRODUK
            with tab1:
                nama = st.text_input("Nama Produk")
                
                kategori = st.selectbox("Kategori", ["Mouse", "Keyboard", "Audio", "Storage", "USB"])
                
                harga = st.number_input("Harga", min_value=0)
                
                stok = st.number_input("Stok", min_value=0)
                
                image_path = st.text_input("Nama File Gambar", placeholder="Misal mouse.jpg")
                
                if st.button("Simpan Produk"):
                    add_product(nama, kategori, harga, stok, f"images/{image_path}")
                    st.success("Produk berhasil ditambahkan")
                    st.rerun()
            # DAFTAR PRODUK
            with tab2:
                products = get_products()
                
                for product in products:
                    st.subheader(product["nama_produk"])
                    st.write(f"Kategori : {product['kategori']}")
                    st.write(f"Harga : Rp {product['harga']:,.0f}".replace(",", "."))
                    st.write(f"Stok : {product['stok']}")
                    st.write(f"Gambar : {product['image_path']}")
                    
                    if st.button(f"Hapus {product['id']}"):
                        delete_product(product["id"])
                        
                        st.rerun()
                    
                    st.divider()
        
        elif menu == "Lihat Transaksi":
            st.title("Semua Transaksi")
            
            transactions = get_all_transactions()
            
            for trx in transactions:
                st.subheader(trx["nama_produk"])
                st.write(f"Customer : {trx['username']}")
                st.write(f"Qty : {trx['qty']}")
                st.write(f"Diskon : {trx['diskon_persen']}%")
                st.write(f"Total Bayar : Rp {trx['total_bayar']:,.0f}".replace(",", "."))
                
                st.divider()

    # =====================
    # CUSTOMER MENU
    # =====================

    else:

        menu = st.sidebar.radio(
            "Menu Customer",
            [
                "Dashboard",
                "Lihat Produk",
                "Riwayat"
            ]
        )

        if menu == "Dashboard":

            st.title("Dashboard Customer")

            st.write(
                f"Selamat datang {user['username']} di Sistem Penjualan Elektronik"
            )

            # st.info(
            #     f"Member : {user['member_type']}"
            # )
            st.success(
                f"Member : {user['member_type']}"
            )
            
            st.write(
                "Gunakan menu Lihat Produk untuk melakukan pembelian."
            )

        # elif menu == "Lihat Produk":
        #     st.title("Daftar Produk")
        #     products = get_products()
        #     cols = st.columns(3)
            
        #     for index, product in enumerate(products):
        #         with cols[index % 3]:
        #             try:
        #                 st.image(product["image_path"],use_container_width=True)
                    
        #             except:
        #                 pass

        #     st.subheader(
        #         product["nama_produk"]
        #     )

        #     st.write(
        #         product["kategori"]
        #     )

        #     st.write(
        #         f"Rp {product['harga']:,.0f}".replace(",", ".")
        #     )

        #     st.write(
        #         f"Stok : {product['stok']}"
        #     )

        # elif menu == "Lihat Produk":
        #     st.title("Daftar Produk")
        #     products = get_products()
            
        #     for product in products:
        #         try:
        #             st.image(product["image_path"], width=200)
        #         except:
        #             st.warning(f"Gambar {product['image_path']} tidak ditemukan")

        #         st.subheader(product["nama_produk"])
        #         st.write(f"Kategori : {product['kategori']}")
        #         st.write(f"Harga : Rp {product['harga']:,.0f}".replace(",", "."))
        #         st.write(f"Stok : {product['stok']}")
                
        #         qty = st.number_input(f"Qty {product['id']}", min_value=1, value=1, key=f"qty_{product['id']}")
                
        #         voucher = st.selectbox(f"Voucher {product['id']}", ["Tidak Valid", "Valid"], key=f"voucher_{product['id']}")
                
        #         if qty > product["stok"]:
        #              st.error("Stok tidak mencukupi")
                     
        #         else:
        #             if st.button(f"Beli Produk {product['id']}"):
        #                 total_belanja = (float(product["harga"]) * qty)
        #                 diskon = hitung_diskon(user["member_type"], voucher, total_belanja)
        #                 total_bayar = (total_belanja - (total_belanja * diskon / 100))
                        
        #                 create_transaction(user["id"], product["id"], qty, total_belanja, voucher, diskon, total_bayar)
        #                 reduce_stock(product["id"], qty)
        #                 st.success(f"Pembelian berhasil. " 
        #                            f"Diskon {diskon}%")
        #                 st.rerun()
                    
        #         st.divider()

        elif menu == "Lihat Produk":
            st.title("Daftar Produk")
            
            products = get_products()
            
            cols = st.columns(3)
            
            for index, product in enumerate(products):
                
                with cols[index % 3]:
                    
                    try:
                        st.image(
                            product["image_path"],
                            width=180)
                    
                    except:
                        st.warning(
                            "Gambar tidak ditemukan")
                    
                    st.subheader(product["nama_produk"])
                    st.write(f"Kategori : {product['kategori']}")
                    st.write(f"Harga : Rp {product['harga']:,.0f}".replace(",", "."))
                    st.write(f"Stok : {product['stok']}")
                    
                    qty = st.number_input(f"Qty", min_value=1, value=1, key=f"qty_{product['id']}")
                    
                    voucher = st.selectbox("Voucher", ["Tidak Valid", "Valid"], key=f"voucher_{product['id']}")
                    
                    if qty > product["stok"]:
                        st.error("Stok tidak mencukupi")
                    
                    else:
                        if st.button(
                            "Beli",
                            key=f"buy_{product['id']}"):
                            
                            total_belanja = (float(product["harga"]) * qty)
                            diskon = hitung_diskon(user["member_type"], voucher, total_belanja)
                            total_bayar = (total_belanja - (total_belanja * diskon / 100))
                            
                            create_transaction(user["id"], product["id"], qty, total_belanja, voucher, diskon, total_bayar)
                            reduce_stock(product["id"], qty)
                            
                            st.success(f"Diskon {diskon}%")
                            st.rerun()

        elif menu == "Riwayat":
            st.title("Riwayat Pembelian")
            
            transactions = get_user_transactions(user["id"])
            
            for trx in transactions:
                st.subheader(trx["nama_produk"])
                st.write(f"Qty : {trx['qty']}")
                st.write(f"Diskon : {trx['diskon_persen']}%")
                st.write(f"Total Belanja : Rp {trx['total_belanja']:,.0f}".replace(",", "."))
                st.write(f"Total Bayar : Rp {trx['total_bayar']:,.0f}".replace(",", "."))
                st.divider()

    # =====================
    # LOGOUT
    # =====================

    if st.sidebar.button("Logout"):

        st.session_state.user = None

        st.rerun()

# =====================
# BELUM LOGIN
# =====================

else:

    menu = st.sidebar.selectbox(
        "Menu",
        [
            "Login",
            "Register"
        ]
    )

    # =====================
    # REGISTER
    # =====================

    if menu == "Register":

        # st.title("Register")

        # username = st.text_input(
        #     "Username"
        # )

        # password = st.text_input(
        #     "Password",
        #     type="password"
        # )

        # member = st.selectbox(
        #     "Member",
        #     [
        #         "Non Member",
        #         "Silver",
        #         "Gold"
        #     ]
        # )

        # if st.button("Register"):

        #     success, msg = register_user(
        #         username,
        #         password,
        #         member
        #     )

        #     if success:
        #         st.success(msg)
        #     else:
        #         st.error(msg)

        col1, col2, col3 = st.columns([1,2,1])

        with col2:
            st.title("Register")
            
            username = st.text_input("Username")
            password = st.text_input("Password", type="password")
            member = st.selectbox("Member", ["Non Member", "Silver", "Gold"])
            
            if st.button("Register"):
                success, msg = register_user(
                    username,
                    password,
                    member
                )
                
                if success:
                    st.success(msg)
                
                else:
                    st.error(msg)

    # =====================
    # LOGIN
    # =====================

    elif menu == "Login":

        # st.title("Login")

        # username = st.text_input(
        #     "Username"
        # )

        # password = st.text_input(
        #     "Password",
        #     type="password"
        # )

        # if st.button("Login"):

        #     user = login_user(
        #         username,
        #         password
        #     )

        #     if user:

        #         st.session_state.user = user

        #         st.rerun()

        #     else:

        #         st.error(
        #             "Username atau password salah"
        #         )

        col1, col2, col3 = st.columns([1,2,1])

        with col2:
            st.title("Login")
            
            username = st.text_input("Username")
            password = st.text_input("Password", type="password")
            
            if st.button("Login"):
                user = login_user(
                    username,
                    password
                )
                
                if user:
                    st.session_state.user = user
                    st.rerun()
                
                else:
                    st.error("Username atau password salah")
