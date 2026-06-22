from abc import ABC, abstractmethod

class BaseCharacter(ABC):
    def __init__(self, base_hp: int):
        self.__base_hp = int(base_hp)
        
    @property
    def base_hp(self):
        return self.__base_hp

    @abstractmethod
    def attack_enemy(self):
        pass

    def __add__(self, other):
        if isinstance(other, BaseCharacter):
            return self.base_hp + other.base_hp
        return NotImplemented


class MagicalStance:
    def attack_enemy(self):
        return 150.0


class Warrior(BaseCharacter):
    def __init__(self, base_hp: int, strength: int):
        super().__init__(base_hp)
        self.strength = int(strength)

    def attack_enemy(self):
        return float(self.strength * 2.5)


class Spellblade(Warrior, MagicalStance):
    def __init__(self, base_hp: int, strength: int):
        super().__init__(base_hp, strength)

    def attack_enemy(self):
        warrior_dmg = Warrior.attack_enemy(self)
        magical_dmg = MagicalStance.attack_enemy(self)
        return warrior_dmg + magical_dmg


class VolcanoZone:
    def activate_buff(self, character):
        print("[Volcano Zone Effect]: Sức nóng dung nham kích hoạt! Gia tăng +20% sát thương cho Warrior!")


def apply_battleground_effect(environment, character):
    if hasattr(environment, "activate_buff"):
        environment.activate_buff(character)


def main():
    current_hero = None
    while True:
        print("\n====== RPG GAME CORE MENU ======")
        print("1. Khởi tạo Ma kiếm sĩ Spellblade & Xem cấu trúc MRO")
        print("2. Ra lệnh tấn công & Kích hoạt chiến trường (Duck Typing)")
        print("3. Thoát chương trình")
        
        try:
            choice = input("Chọn chức năng (1-3): ").strip()
            
            match choice:
                case "1":
                    print("\n--- KHỞI TẠO MA KIẾM SĨ SPELLBLADE ---")
                    hp = int(input("Nhập lượng máu cơ bản (HP): "))
                    strength = int(input("Nhập chỉ số sức mạnh (Strength): "))
                    
                    current_hero = Spellblade(base_hp=hp, strength=strength)
                    print(f"\n[Thành công]: Khởi tạo nhân vật Spellblade thành công!")
                    
                    mro_chain = " → ".join([cls.__name__ for cls in Spellblade.__mro__])
                    print(f"[MRO Architecture]: {mro_chain}")
                    
                    total_hp = current_hero + current_hero
                    print(f"[Overloading __add__]: Tổng HP tích lũy khi gộp đội hình: {total_hp}")
                    
                case "2":
                    if current_hero is None:
                        print("\n[Lỗi]: Vui lòng chọn chức năng 1 để khởi tạo nhân vật trước!")
                        continue
                        
                    print("\n--- THI THIẾT KẾ GIAO TRANH & DUCK TYPING ---")
                    damage = current_hero.attack_enemy()
                    print(f"[Đa hình] Spellblade vung kiếm ma thuật gây tổng sát thương: {damage} DMG")
                    
                    print("[Duck Typing]: Xác thực môi trường trận đấu thành công!")
                    zone = VolcanoZone()
                    apply_battleground_effect(zone, current_hero)
                    
                case "3":
                    print("Thoát chương trình!")
                    break
                    
                case _:
                    print("Chức năng không hợp lệ. Vui lòng chọn lại (1-3).")
                    
        except ValueError:
            print("[Lỗi dữ liệu]: Vui lòng nhập đúng định dạng số nguyên cho các chỉ số!")
        except Exception as e:
            print(f"[Hệ thống báo lỗi]: {e}")
main()