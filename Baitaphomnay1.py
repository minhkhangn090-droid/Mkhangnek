S = input("Nhập đoạn văn bản : ")
k = input("Nhập từ khóa : ")
if k.lower() in S.lower():
    print("Tìm thấy từ khóa trong văn bản")
else:
    print("Không tìm thấy từ khóa trong văn bản")
    
mt = input("Nhập vào một câu : ")
danh_sach = mt.split()
so_luong= len(danh_sach)
print("Số lượng từ:", so_luong)
print("Danh sách các từ:", danh_sach)

van_ban = input("Nhập đoạn văn bản: ")
tu_cu = input("Nhập từ cần thay thế: ")
tu_moi = input("Nhập từ mới: ")
if van_ban.find(tu_cu) != -1:
    van_ban_moi = van_ban.replace(tu_cu, tu_moi)
    print("Văn bản sau khi thay thế:", van_ban_moi)
else:
    print("Không tìm thấy từ cần thay thế trong văn bản")

n = input("Nhập câu văn cần chuẩn hóa: ")
ket_qua = " ".join(n.split()).capitalize()
print("Câu sau khi chuẩn hóa:", ket_qua)
 

n = input("Nhập văn bản: ")
ds_tu = n.lower().split()
tu_nhieu_nhat = ""
max = 0
for tu in ds_tu:
    so_lan = ds_tu.count(tu)
    if so_lan > max:
        max = so_lan
        tu_nhieu_nhat = tu
print("Từ xuất hiện nhiều nhất là:", tu_nhieu_nhat)
print("Số lần xuất hiện là:", max)





