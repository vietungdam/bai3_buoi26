from abc import ABC, abstractmethod

# --- THIẾT KẾ CÁC LỚP ĐỐI TƯỢNG ---

class Champion(ABC):
    """Lớp trừu tượng quản lý quân cờ cơ bản. Bẫy 1: Không thể khởi tạo trực tiếp."""
    
    def __init__(self, champion_id, name, base_hp, base_atk):
        self.champion_id = champion_id
        self.name = name
        # Bẫy 2: Nếu nhập <= 0, tự động đưa về 100
        self.base_hp = base_hp if base_hp > 0 else 100
        self.base_atk = base_atk if base_atk > 0 else 100

    @abstractmethod
    def calculate_skill_damage(self):
        """Bắt buộc các lớp con tự định nghĩa sát thương kỹ năng"""
        pass

    def get_combat_power(self):
        """Tính điểm chiến lực tổng hợp"""
        return self.base_hp + (self.calculate_skill_damage() * 1.5)

    def __add__(self, other):
        """Nạp chồng toán tử + để cộng dồn chiến lực. Có thể cộng với object khác hoặc số 0 (int/float)"""
        if isinstance(other, (int, float)):
            return self.get_combat_power() + other
        return self.get_combat_power() + other.get_combat_power()

    def __radd__(self, other):
        """Hỗ trợ phép cộng từ chiều ngược lại (vd: 0 + object)"""
        return self.__add__(other)

    def __gt__(self, other):
        """Nạp chồng toán tử > để so sánh chiến lực 2 quân cờ"""
        return self.get_combat_power() > other.get_combat_power()


class Warrior(Champion):
    """Lớp chiến binh cận chiến"""
    def __init__(self, champion_id, name, base_hp, base_atk, shield_bonus):
        super().__init__(champion_id, name, base_hp, base_atk)
        self.shield_bonus = int(shield_bonus)

    def calculate_skill_damage(self):
        return (self.base_atk * 2) + self.shield_bonus


class Mage(Champion):
    """Lớp Pháp Sư"""
    def __init__(self, champion_id, name, base_hp, base_atk, ability_power):
        super().__init__(champion_id, name, base_hp, base_atk)
        self.ability_power = float(ability_power)

    def calculate_skill_damage(self):
        return self.base_atk * self.ability_power


# --- NGHIỆP VỤ HỆ THỐNG ---

class AutoBattlerManager:
    def __init__(self):
        # Khởi tạo bể tướng mặc định dùng Dictionary để tra cứu nhanh bằng ID
        self.champion_pool = {
            "WAR01": Warrior("WAR01", "Rikkei Knight", 1200, 300, 150),
            "WAR02": Warrior("WAR02", "Steel Guardian", 1500, 250, 200),
            "MAG01": Mage("MAG01", "Rikkei Wizard", 800, 500, 2.0)
        }

    def show_champions(self):
        """Chức năng 1: Hiển thị bể tướng"""
        print("\n--- DANH SÁCH QUÂN CỜ TRONG BỂ TƯỚNG ---")
        print(f"{'Mã':<7} | {'Tên tướng':<18} | {'Hệ':<8} | {'HP':<5} | {'ATK':<5} | {'Chỉ số riêng':<15} | {'Chiến lực'}")
        print("-" * 80)
        for champ_id, champ in self.champion_pool.items():
            he_phai = "Warrior" if isinstance(champ, Warrior) else "Mage"
            chi_so = f"Armor: {champ.shield_bonus}" if isinstance(champ, Warrior) else f"AP: {champ.ability_power}"
            print(f"{champ_id:<7} | {champ.name:<18} | {he_phai:<8} | {champ.base_hp:<5} | {champ.base_atk:<5} | {chi_so:<15} | {champ.get_combat_power():.0f}")
        print("-" * 80)

    def add_champion(self):
        """Chức năng 2: Thêm tướng mới"""
        print("\n--- TẠO TƯỚNG MỚI ---")
        champ_id = input("Nhập mã tướng: ").strip().upper()
        
        # Bẫy 4: Trùng mã tướng
        if champ_id in self.champion_pool:
            print("❌ Lỗi: Mã tướng đã tồn tại!")
            return

        name = input("Nhập tên tướng: ").strip()
        he = input("Chọn hệ (1-Warrior, 2-Mage): ").strip()

        try:
            hp = int(input("Nhập HP: "))
            atk = int(input("Nhập ATK: "))
            
            if he == '1':
                armor = int(input("Nhập Armor: "))
                new_champ = Warrior(champ_id, name, hp, atk, armor)
            elif he == '2':
                ap = float(input("Nhập Ability Power (Hệ số AP vd: 1.5): "))
                new_champ = Mage(champ_id, name, hp, atk, ap)
            else:
                print("❌ Lỗi: Hệ không hợp lệ!")
                return

            self.champion_pool[champ_id] = new_champ
            print(f"\n✅ Thêm tướng thành công! \nMã: {champ_id} | Tên: {name} | Chiến lực: {new_champ.get_combat_power():.0f}")

        except ValueError:
            print("❌ Lỗi: Sai định dạng số! Vui lòng nhập lại.")

    def compare_champions(self):
        """Chức năng 3: So sánh bằng toán tử >"""
        print("\n--- SO SÁNH SỨC MẠNH 2 QUÂN CỜ ---")
        id1 = input("Nhập mã tướng thứ nhất: ").strip().upper()
        id2 = input("Nhập mã tướng thứ hai: ").strip().upper()

        # Bẫy 3: Mã tướng không tồn tại
        if id1 not in self.champion_pool or id2 not in self.champion_pool:
            print("❌ Mã tướng không hợp lệ, bỏ qua!")
            return

        c1 = self.champion_pool[id1]
        c2 = self.champion_pool[id2]
        
        print("\nThông tin so sánh:")
        print(f"{c1.champion_id} - {c1.name} | Chiến lực: {c1.get_combat_power():.0f}")
        print(f"{c2.champion_id} - {c2.name} | Chiến lực: {c2.get_combat_power():.0f}")

        # Sử dụng Operator Overloading
        if c1 > c2:
            print(f"👉 Kết quả: {c1.name} mạnh hơn {c2.name}.")
        elif c2 > c1:
            print(f"👉 Kết quả: {c2.name} mạnh hơn {c1.name}.")
        else:
            print("👉 Kết quả: Hai tướng hòa nhau.")

    def calculate_team_power(self):
        """Chức năng 4: Tính tổng chiến lực bằng toán tử +"""
        print("\n--- TÍNH TỔNG CHIẾN LỰC ĐỘI HÌNH RA SÂN ---")
        team_ids = input("Nhập danh sách mã tướng, cách nhau bằng dấu phẩy: ").strip().upper()
        id_list = [i.strip() for i in team_ids.split(",")]

        valid_team = []
        for champ_id in id_list:
            if champ_id in self.champion_pool:
                valid_team.append(self.champion_pool[champ_id])
            else:
                print(f"⚠️ Bỏ qua mã {champ_id} vì không tồn tại!")

        if not valid_team:
            return

        print("\nDanh sách đội hình:")
        for idx, champ in enumerate(valid_team, 1):
            print(f"{idx}. {champ.champion_id} - {champ.name} | Chiến lực: {champ.get_combat_power():.0f}")

        # Sử dụng hàm sum() để kích hoạt toán tử + (__add__ / __radd__) cho toàn bộ list
        total_power = sum(valid_team)
        print(f"💪 Tổng chiến lực đội hình: {total_power:.0f}")

    def run(self):
        """Vòng lặp menu chính"""
        while True:
            print("\n" + "="*30)
            print("1. Hiển thị bể tướng")
            print("2. Thêm tướng mới")
            print("3. So sánh 2 quân cờ")
            print("4. Tính tổng đội hình")
            print("5. Thoát")
            choice = input("Chọn chức năng (1-5): ").strip()

            if choice == '1': self.show_champions()
            elif choice == '2': self.add_champion()
            elif choice == '3': self.compare_champions()
            elif choice == '4': self.calculate_team_power()
            elif choice == '5':
                print("Cảm ơn bạn đã sử dụng Rikkei RPG - Auto-Battler Manager!")
                break
            else: print("❌ Lựa chọn không hợp lệ!")

# Khởi chạy chương trình
if __name__ == "__main__":
    game = AutoBattlerManager()
    game.run()