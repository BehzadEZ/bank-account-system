<div dir="rtl">

# سیستم مدیریت حساب بانکی

پروژه پایانی کارگاه کامپیوتر، نوشته‌شده با پایتون.

## امکانات

- واریز، برداشت و بستن حساب
- جلوگیری از موجودی منفی با `@property`
- ثبت تاریخچه تراکنش‌ها (فقط‌خواندنی)
- مقایسه و جمع حساب‌ها با عملگرهای پایتون
- پشتیبانی از `len`، ایندکس، `float` و `bool`

## اجرا

</div>

```bash
python bank_account.py
```

<div dir="rtl">

## نمونه استفاده

</div>

```python
account = BankAccount("Ali", 5000)
account.deposit(2000)
account += 1000
print(account)          # حساب Ali | موجودی: 8000 تومان
print(account.history)  # ['Deposit: 2000', 'Deposit: 1000']
```

<div dir="rtl">

## نویسنده

بهزاد اسماعیل‌زاده

</div>
