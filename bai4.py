from abc import ABC, abstractmethod
import sys


class Equipment(ABC):

    @abstractmethod
    def calculate_total_damage(self) -> float:
        pass


class Weapon(Equipment):

    def __init__(self, name: str, base_damage: float, upgrade_level: int = 0):
        self.name = " ".join(name.strip().split()).title()
        self.base_damage = base_damage
        self.upgrade_level = upgrade_level

    def calculate_total_damage(self) -> float:
        return float(self.base_damage + (self.upgrade_level * 10))

    def __gt__(self, other):
        if not isinstance(other, Equipment):
            print("Chỉ có thể dung hợp/so sánh giữa các trang bị!")
            return NotImplemented
        return self.calculate_total_damage() > other.calculate_total_damage()

    def __add__(self, other):
        if not isinstance(other, Equipment):
            print("Chỉ có thể dung hợp/so sánh giữa các trang bị!")
            return NotImplemented
            
        new_name = f"Fusion({self.name} + {other.name})"
        new_base_damage = self.base_damage + other.base_damage
        new_upgrade_level = self.upgrade_level + other.upgrade_level
        
        return Weapon(new_name, new_base_damage, new_upgrade_level)


class MagicMixin:

    def __init__(self, magic_power: float):
        self.magic_power = magic_power

    def cast_glow(self) -> None:
        print(f">> Vũ khí phát sáng hào quang ma thuật! (Quyền năng: {self.magic_power})")


class MagicSword(Weapon, MagicMixin):

    def __init__(self, name: str, base_damage: float, upgrade_level: int, magic_power: float):
        Weapon.__init__(self, name, base_damage, upgrade_level)
        MagicMixin.__init__(self, magic_power)

    def calculate_total_damage(self) -> float:
        return float(Weapon.calculate_total_damage(self) + self.magic_power)


def handle_view_inventory(inventory: list) -> None:
    print("--- KHO VŨ KHÍ CỦA NGƯỜI CHƠI ---")
    if not inventory:
        print("Kho vũ khí hiện đang trống.")
        print("Vui lòng rèn vũ khí bằng Chức năng 2 hoặc Chức năng 3.")
        return

    print(f"{'STT':<5} | {'Tên vũ khí':<25} | {'Loại':<12} | {'Cấp':<5} | Sát thương tổng")
    print("-" * 65)
    for index, item in enumerate(inventory, start=1):
        type_name = item.__class__.__name__
        print(f"{index:<5} | {item.name:<25} | {type_name:<12} | {item.upgrade_level:<5} | {item.calculate_total_damage():.0f}")


def handle_forge_weapon(inventory: list) -> None:
    print("--- RÈN VŨ KHÍ VẬT LÝ ---")
    name = input("Nhập tên vũ khí: ").strip()
    if not name:
        print("Tên vũ khí không được để trống!")
        return

    try:
        base_damage = float(input("Nhập sát thương gốc: "))
        upgrade_level = int(input("Nhập cấp cường hóa: "))
        if base_damage <= 0 or upgrade_level <= 0:
            print("Giá trị phải lớn hơn 0!")
            return
    except ValueError:
        print("Lỗi: Thông số nhập vào không đúng định dạng số!")
        return

    new_weapon = Weapon(name, base_damage, upgrade_level)
    inventory.append(new_weapon)
    print(">> Rèn vũ khí vật lý thành công!")
    print(f"Tên vũ khí: {new_weapon.name}")
    print("Loại: Weapon")
    print(f"Cấp cường hóa: {new_weapon.upgrade_level}")
    print(f"Sát thương tổng: {new_weapon.calculate_total_damage():.0f}")


def handle_forge_magic_sword(inventory: list) -> None:
    print("--- RÈN KIẾM MA THUẬT ---")
    name = input("Nhập tên kiếm ma thuật: ").strip()
    if not name:
        print("Tên vũ khí không được để trống!")
        return

    try:
        base_damage = float(input("Nhập sát thương gốc: "))
        upgrade_level = int(input("Nhập cấp cường hóa: "))
        magic_power = float(input("Nhập sức mạnh phép thuật: "))
        if base_damage <= 0 or upgrade_level <= 0 or magic_power <= 0:
            print("Giá trị phải lớn hơn 0!")
            return
    except ValueError:
        print("Lỗi: Thông số nhập vào không đúng định dạng số!")
        return

    new_magic_sword = MagicSword(name, base_damage, upgrade_level, magic_power)
    inventory.append(new_magic_sword)
    print(">> Rèn kiếm ma thuật thành công!")
    new_magic_sword.cast_glow()
    print(f"Tên vũ khí: {new_magic_sword.name}")
    print("Loại: MagicSword")
    print(f"Cấp cường hóa: {new_magic_sword.upgrade_level}")
    print(f"Sát thương gốc: {new_magic_sword.base_damage:.0f}")
    print(f"Sức mạnh phép thuật: {new_magic_sword.magic_power:.0f}")
    print(f"Sát thương tổng: {new_magic_sword.calculate_total_damage():.0f}")


def handle_appraise_weapons(inventory: list) -> None:
    print("--- THẨM ĐỊNH VŨ KHÍ ---")
    if len(inventory) < 2:
        print("Cần ít nhất 2 vũ khí trong kho để thẩm định!")
        return

    w1 = inventory[0]
    w2 = inventory[1]

    print("Vũ khí thứ nhất:")
    print(f"{w1.name} | Loại: {w1.__class__.__name__} | Sát thương: {w1.calculate_total_damage():.0f}\n")
    print("Vũ khí thứ hai:")
    print(f"{w2.name} | Loại: {w2.__class__.__name__} | Sát thương: {w2.calculate_total_damage():.0f}\n")

    print("Kết quả: ", end="")
    if w1 > w2:
        print(f"{w1.name} mạnh hơn {w2.name}.")
    elif w2 > w1:
        print(f"{w2.name} mạnh hơn {w1.name}.")
    else:
        print("Hai vũ khí có sức mạnh ngang nhau.")


def handle_fusion_weapons(inventory: list) -> None:
    print("--- DUNG HỢP VŨ KHÍ ---")
    if len(inventory) < 2:
        print("Cần ít nhất 2 vũ khí trong kho để dung hợp!")
        return

    print("Đang dung hợp 2 vũ khí đầu tiên trong kho...\n")
    w1 = inventory[0]
    w2 = inventory[1]

    print(f"Vũ khí 1: {w1.name} | Cấp: {w1.upgrade_level} | Sát thương: {w1.calculate_total_damage():.0f}")
    print(f"Vũ khí 2: {w2.name} | Cấp: {w2.upgrade_level} | Sát thương: {w2.calculate_total_damage():.0f}\n")

    new_weapon = w1 + w2
    if new_weapon is NotImplemented or new_weapon is None:
        return

    inventory.pop(0)
    inventory.pop(0)
    inventory.insert(0, new_weapon)

    print(">> Dung hợp vũ khí thành công!")
    print(f"Đã xóa khỏi kho: {w1.name}")
    print(f"Đã xóa khỏi kho: {w2.name}\n")
    print(f"Vũ khí mới: {new_weapon.name}")
    print("Loại: Weapon")
    print(f"Cấp cường hóa: {new_weapon.upgrade_level}")
    print(f"Sát thương tổng: {new_weapon.calculate_total_damage():.0f}")


def display_menu() -> None:
    print("===== LÒ RÈN VŨ KHÍ RIKKEI STUDIOS ===================")
    print("1. Xem kho vũ khí & Sát thương tổng")
    print("2. Rèn Vũ khí Vật lý (Tạo Weapon)")
    print("3. Rèn Kiếm Ma Thuật (Tạo MagicSword)")
    print("4. Thẩm định vũ khí (So sánh lớn hơn)")
    print("5. Dung hợp vũ khí (Cộng dồn cấp độ)")
    print("6. Thoát game")
    print("======================================================")


user_inventory = []

while True:
    display_menu()
    choice = input("Chọn chức năng (1-6): ").strip()

    if choice == "1":
        handle_view_inventory(user_inventory)
    elif choice == "2":
        handle_forge_weapon(user_inventory)
    elif choice == "3":
        handle_forge_magic_sword(user_inventory)
    elif choice == "4":
        handle_appraise_weapons(user_inventory)
    elif choice == "5":
        handle_fusion_weapons(user_inventory)
    elif choice == "6":
        print("Thoát Lò Rèn. Hẹn gặp lại Anh hùng!")
        sys.exit(0)
    else:
        print("Chức năng không hợp lệ, vui lòng chọn lại số từ 1 đến 6.")