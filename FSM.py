from engine import Engine

class State:
    def __init__(self, name):
        self.name = name

class FSM:
    def __init__(self):
        # 1. Definisikan State Utama
        self.S_INIT = State("INIT")
        self.S_ORDERING = State("ORDERING")
        self.S_CONFIRM = State("CONFIRM")
        self.S_DONE = State("DONE")
        
        # State Awal
        self.state = self.S_INIT
        
        # Inisialisasi NLP Engine & Variabel
        self.nlp = Engine()
        self.cart = []
        self.response = ""

    def get_response(self):
        return self.response

    def step(self, user_input=None):
        # Jika baru pertama kali jalan / bot direset
        if user_input is None:
            self.state = self.S_INIT
            self.cart = []
            self.response = "Halo! Selamat datang di **Logic Coffee Shop** ☕\n\nMau pesan apa hari ini? Silakan ketik pesanan Anda."
            return

        # Ambil Intent dan Order Data dari NLP Engine
        intent = self.nlp.detect_intent(user_input)
        orders = self.nlp.parse_orders(user_input)

        # global reset jika mendeteksi intent RESET
        if intent == "RESET":
            self.step(None)
            return

        # ------------------ STATE: INIT ------------------
        if self.state == self.S_INIT:
            if intent == "ASK_MENU":
                self.response = "Berikut adalah menu andalan kami:\n- **Kopi**: Rp 15.000\n- **Matcha**: Rp 25.000\n- **Teh**: Rp 12.000\n- **Latte**: Rp 30.000\n\nSilakan sebutkan menu yang ingin Anda pesan beserta jumlahnya!"
            elif orders:
                self.cart.extend(orders)
                self.state = self.S_ORDERING
                self.response = f"Berhasil menambahkan ke keranjang! Apakah ada tambahan lain? \n\nKetik **'Selesai'** jika sudah cukup."
            else:
                self.response = "Maaf, saya tidak mengerti. Anda bisa langsung memesan seperti: *'Pesan kopi 2 dan teh 1'* atau ketik *'menu'*."

        # ------------------ STATE: ORDERING ------------------
        elif self.state == self.S_ORDERING:
            if intent == "CANCEL ALL":
                self.cart = []
                self.state = self.S_INIT
                self.response = "Keranjang Anda telah dikosongkan. Mau mulai memesan dari awal?"
            elif intent == "CHECKOUT" or intent == "CONFIRM_YES":
                if self.cart:
                    self.state = self.S_CONFIRM
                    self.response = "Baik, mohon konfirmasi pesanan Anda. Apakah semua pesanan di keranjang sudah benar? (Ketik **'Ya'** / **'Tidak'**)"
                else:
                    self.state = self.S_INIT
                    self.response = "Keranjang Anda kosong. Silakan masukkan pesanan terlebih dahulu."
            elif orders:
                self.cart.extend(orders)
                self.response = "Pesanan ditambahkan ke keranjang! Ada pesanan lain? Atau ketik **'Selesai'** untuk checkout."
            else:
                self.response = "Saya masih mencatat pesanan Anda. Ketik menu tambahan atau ketik **'Selesai'** jika sudah."

        # ------------------ STATE: CONFIRM ------------------
        elif self.state == self.S_CONFIRM:
            if intent == "CONFIRM_YES" or user_input.lower() in ['ya', 'yes', 'betul', 'benar']:
                self.state = self.S_DONE
                self.response = "🎉 Terima kasih! Pesanan Anda telah diterima dan sedang diproses oleh barista kami. Silakan lakukan pembayaran di kasir."
            elif intent == "CONFIRM_NO" or user_input.lower() in ['tidak', 'no', 'salah']:
                self.state = self.S_ORDERING
                self.response = "Siaap, silakan koreksi atau tambahkan pesanan Anda kembali di kolom chat."
            else:
                self.response = "Mohon jawab dengan **'Ya'** jika pesanan sudah sesuai, atau **'Tidak'** untuk mengubah pesanan."

        # ------------------ STATE: DONE ------------------
        elif self.state == self.S_DONE:
            self.response = "Pesanan Anda sebelumnya sudah selesai diproses. Jika ingin membuat pesanan baru, silakan ketik **'Reset'**."
