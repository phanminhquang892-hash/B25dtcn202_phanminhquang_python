import json
def load_data():
    try:
        with open("data.json", "r", encoding="utf-8") as file:
            return json.load(file)
    except:
        return []

def save_data(player_list):
    with open("data.json", "w", encoding="utf-8") as file:
        json.dump(player_list, file, ensure_ascii=False, indent=4)
def calculate_award(goal, assist):

    score = goal * 2 + assist

    if score > 40:
        award = "VANG"

    elif score > 20:
        award = "BAC"

    else:
        award = "DONG"

    return score, award
player_list = []

while True:
    print("\n========== QUAN LY CAU THU BONG DA ==========")
    print("1. Hiển thị danh sách cầu thủ")
    print("2. Thêm mới cầu thủ")
    print("3. Cập nhật thông tin cầu thủ")
    print("4. Xóa cầu thủ")
    print("5. Tìm kiếm cầu thủ")
    print("6. Sắp xếp danh sách cầu thủ")
    print("7. Thống kê danh hiệu")
    print("8. Thống kê số lượng cầu thủ theo danh hiệu")
    print("9. Hiển thị cầu thủ nhiều và ít thành tích nhất")
    print("10. Thoát")
    try:
        choice = int(input("Chọn chức năng: "))

    except :
        print("Lựa chọn không hợp lệ!")
        continue

    match choice:
        case 1:
            player_list = load_data()

            if len(player_list) == 0:
                print("Danh sách rỗng!")
                continue

            print("-" * 110)
            print(f"{'STT':<5}{'MA':<10}{'TEN':<20}{'TRAN':<10}{'BAN THANG':<15}{'KIEN TAO':<15}{'DIEM':<10}{'DANH HIEU'}")
            print("-" * 110)

            for i, player in enumerate(player_list, start=1):

                print(
                    f"{i:<5}"
                    f"{player['ma_ct']:<10}"
                    f"{player['ten_ct']:<20}"
                    f"{player['so_tran']:<10}"
                    f"{player['ban_thang']:<15}"
                    f"{player['kien_tao']:<15}"
                    f"{player['diem_thanh_tich']:<10}"
                    f"{player['danh_hieu']}"
                )

        case 2:

            player_list = load_data()

            ma_ct = input("Nhập mã cầu thủ: ").strip().upper()

            duplicate = False

            for player in player_list:

                if player["ma_ct"] == ma_ct:
                    duplicate = True
                    break

            if duplicate:
                print("Mã cầu thủ đã tồn tại!")
                continue

            ten_ct = input("Nhập tên cầu thủ: ").strip().upper()

            try:
                so_tran = int(input("Nhập số trận: "))
                ban_thang = int(input("Nhập bàn thắng: "))
                kien_tao = int(input("Nhập kiến tạo: "))

            except ValueError:
                print("Dữ liệu không hợp lệ!")
                continue

            if so_tran < 0 or ban_thang < 0 or kien_tao < 0:
                print("Các chỉ số phải >= 0")
                continue

            diem_thanh_tich, danh_hieu = calculate_award(ban_thang, kien_tao)

            new_player = {
                "ma_ct": ma_ct,
                "ten_ct": ten_ct,
                "so_tran": so_tran,
                "ban_thang": ban_thang,
                "kien_tao": kien_tao,
                "diem_thanh_tich": diem_thanh_tich,
                "danh_hieu": danh_hieu
            }

            player_list.append(new_player)

            save_data(player_list)

            print("Thêm cầu thủ thành công!")

        case 3:

            player_list = load_data()

            ma_ct = input("Nhập mã cầu thủ: ").strip().upper()

            found = False

            for player in player_list:

                if player["ma_ct"] == ma_ct:

                    try:
                        ban_thang = int(input("Nhập bàn thắng mới: "))
                        kien_tao = int(input("Nhập kiến tạo mới: "))

                    except ValueError:
                        print("Dữ liệu không hợp lệ!")
                        found = True
                        break

                    if ban_thang < 0 or kien_tao < 0:
                        print("Dữ liệu phải >= 0")
                        found = True
                        break

                    player["ban_thang"] = ban_thang
                    player["kien_tao"] = kien_tao

                    diem_thanh_tich, danh_hieu = calculate_award(ban_thang, kien_tao)

                    player["diem_thanh_tich"] = diem_thanh_tich
                    player["danh_hieu"] = danh_hieu

                    save_data(player_list)

                    print("Cập nhật thành công!")

                    found = True
                    break

            if not found:
                print("Không tìm thấy cầu thủ!")
        case 4:
            player_list = load_data()

            ma_ct = input("Nhập mã cầu thủ cần xóa: ").strip().upper()

            found = False

            for player in player_list:

                if player["ma_ct"] == ma_ct:

                    confirm = input("Bạn có chắc muốn xóa? (Y/N): ").strip().upper()

                    if confirm == "Y":

                        player_list.remove(player)

                        save_data(player_list)

                        print("Xóa thành công!")

                    found = True
                    break

            if not found:
                print("Không tìm thấy cầu thủ!")
        case 5:
            player_list = load_data()

            keyword = input("Nhập tên hoặc mã cầu thủ: ").strip().upper()

            found = False

            for player in player_list:

                if keyword == player["ma_ct"] or keyword in player["ten_ct"]:

                    print(player)

                    found = True

            if not found:
                print("Không tìm thấy dữ liệu!")
        case 6:
            player_list = load_data()

            print("1. Theo điểm thành tích")
            print("2. Theo bàn thắng")

            try:
                sort_choice = int(input("Chọn: "))

            except ValueError:
                print("Lựa chọn không hợp lệ!")
                continue

            if sort_choice == 1:

                player_list.sort(
                    key=lambda x: x["diem_thanh_tich"],
                    reverse=True
                )

            elif sort_choice == 2:

                player_list.sort(
                    key=lambda x: x["ban_thang"],
                    reverse=True
                )

            else:
                print("Lựa chọn không hợp lệ!")
                continue

            save_data(player_list)

            print("Sắp xếp thành công!")
        case 7:
            player_list = load_data()
            vang = 0
            bac = 0
            dong = 0
            for player in player_list:

                if player["danh_hieu"] == "VANG":
                    vang += 1

                elif player["danh_hieu"] == "BAC":
                    bac += 1

                else:
                    dong += 1

            print(f"VANG: {vang}")
            print(f"BAC: {bac}")
            print(f"DONG: {dong}")

        case 8:
            player_list = load_data()
            result = {
                "VANG": 0,
                "BAC": 0,
                "DONG": 0
            }
            for player in player_list:
                result[player["danh_hieu"]] += 1

            print(result)

        case 9:
            player_list = load_data()

            if len(player_list) == 0:
                print("Danh sách rỗng!")
                continue
            max_score = max(player["diem_thanh_tich"] for player in player_list)
            min_score = min(player["diem_thanh_tich"] for player in player_list)
            print("\n===== CAU THU CAO NHAT =====")

            for player in player_list:

                if player["diem_thanh_tich"] == max_score:
                    print(player)
            print("\n===== CAU THU THAP NHAT =====")

            for player in player_list:

                if player["diem_thanh_tich"] == min_score:
                    print(player)
        case 10:
            print("Thoát chương trình!")
            break
        case _:

            print("Lựa chọn không hợp lệ!")
