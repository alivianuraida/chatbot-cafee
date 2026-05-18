import re

class Engine():
    def __init__(self):
        # Array Menu (diperbaiki dari 'prince' menjadi 'price')
        self.menu_data = {
            'kopi' : {'price': 15000, 'desc': 'Kopi Arabika dengan Aroma Wangi', 'emoji': '☕'},
            'matcha': {'price': 25000, 'desc' :'Matcha asli khas Jepang', 'emoji': '🍵'},
            'teh' : {'price': 12000, 'desc' :'Teh dengan rasa pahit alami', 'emoji': '🫖'},
            'latte':{'price': 30000, 'desc' :'Kopi dengan rasa manis legit', 'emoji': '🥛'},
        }

        # regex Patterns
        self.re_number = r"\b(\d+)\b" 
        menu_keys = "|".join(self.menu_data.keys())
        self.re_menu = rf"\b({menu_keys})\b" 
        self.re_split = r"[,.]|\bdan\b|\b&\b" 

        # Regex untuk pembatalan/pengurangan 
        self.re_cancel_all = r"\b(batalkan semua|hapus semua|reset keranjang|kosongkan)\b"
        self.re_reduce = r"\b(batalkan|kurangi|tidak jadi|hapus|cancel)\b"

    def _parse_single_segment(self, text):
        text = text.lower()
        menu_match = re.search(self.re_menu, text)
        if not menu_match:
            return None
            
        item_key = menu_match.group(1)
        
        # Mencari jumlah (diperbaiki dari groub ke group)
        qty_match = re.search(self.re_number, text)
        qty = int(qty_match.group(1)) if qty_match else 1
        
        return {
            "item" : item_key,
            "qty" : qty,
            "price" : self.menu_data[item_key]['price'],
            "emoji" : self.menu_data[item_key]['emoji']
        }

    def parse_orders(self, full_text):
        segments = re.split(self.re_split, full_text)
        found_orders = []
        for segment in segments:
            if segment.strip():
                order = self._parse_single_segment(segment)
                if order: 
                    found_orders.append(order)
        return found_orders

    def detect_intent(self, text): 
        text = text.lower()
        if re.search(r"\b(reset|ulang|batal semua)\b", text):
            return "RESET"
        if re.search(self.re_cancel_all, text):
            return "CANCEL ALL"
        if re.search(self.re_reduce, text):
            return "REDUCE_ITEM"
        if re.search(r"\b(menu|daftar|apa saja|jual apa|list)\b", text):
            return "ASK_MENU"
        if re.search(r"\b(selesai|bayar|checkout|cukup)\b", text):
            return "CHECKOUT"
        if re.search(r"\b(ya|yes|betul|benar|oke|ok)\b", text):
            return "CONFIRM_YES"
        if re.search(r"\b(tidak|no|salah|bukan)\b", text):
            return "CONFIRM_NO"
        return "UNKNOWN"