def malumotlar(ism, familiya, tyil, tjoy, email=None, tel=None):
    """Foydalanuvchi haqida ma'lumotlarni lug'at ko'rinishida qaytaruvchi funksiya"""
    malumot = {
        'ism': ism,
        'familiya': familiya,
        'tyil': tyil,
        'tjoy': tjoy
    }
    if email:
        malumot['email'] = email
    if tel:
        malumot['tel'] = tel
    return malumot
print(malumotlar('Alijon', 'Valiyev', 1995, 'Toshkent'))