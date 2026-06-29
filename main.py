import asyncio
import logging
import sys
from aiogram import Bot, Dispatcher, html
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.filters import CommandStart, Command
from aiogram.types import Message, CallbackQuery
import buttons
TOKEN = "8784975339:AAFJuL_7dQ5XK-gCZ4xs8CDuihdi8Mjl6KQ"
dp = Dispatcher()

@dp.message(CommandStart())
async def command_start_handler(message: Message):
    await message.answer(f"㋡ Salom, •─♛ Akbar ♛─•", reply_markup=buttons.reply_buttons)

@dp.message(Command("toshkent"))
async def toshkent_tumanlari(message: Message):
    await message.answer("Toshkent viloyati tanlandi. Mana toshkent tumanlari👇👇👇", reply_markup=buttons.inline_toshkent_buttons)

@dp.message(Command("samarqand"))
async def samarqand_tumanlari(message: Message):
    await message.answer("Samarqand viloyati tanlandi. Mana samarqand tumanlari👇👇👇", reply_markup=buttons.inline_samarqand_buttons)

@dp.message(Command("andijon"))
async def andijon_tumanlari(message: Message):
    await message.answer("Andijon viloyati tanlandi. Mana andijon tumanlari👇👇👇", reply_markup=buttons.inline_andijon_buttons)

@dp.message(Command("fargona"))
async def fargona_tumanlari(message: Message):
    await message.answer("Fargona viloyati tanlandi. Mana fargona tumanlari👇👇👇", reply_markup=buttons.inline_fargona_buttons)

@dp.message(Command("buxoro"))
async def buxoro_tumanlari(message: Message):
    await message.answer("Buxoro viloyati tanlandi. Mana buxoro tumanlari👇👇👇", reply_markup=buttons.inline_buxoro_buttons)

@dp.message(Command("navoiy"))
async def navoiy_tumanlari(message: Message):
    await message.answer("Navoiy viloyati tanlandi. Mana navoiy tumanlari👇👇👇", reply_markup=buttons.inline_navoiy_buttons) 

@dp.message(Command("namangan"))
async def namangan_tumanlari(message: Message):
    await message.answer("Namangan viloyati tanlandi. Mana namangan tumanlari👇👇👇", reply_markup=buttons.inline_namangan_buttons)

@dp.message(Command("sirdaryo"))
async def sirdaryo_tumanlari(message: Message):
    await message.answer("Sirdaryo viloyati tanlandi. Mana sirdaryo tumanlari👇👇👇", reply_markup=buttons.inline_sirdaryo_buttons)

@dp.message(Command("xorazm"))
async def xorazm_tumanlari(message: Message):
    await message.answer("Xorazm viloyati tanlandi. Mana xorazm tumanlari👇👇👇", reply_markup=buttons.inline_xorazm_buttons)

@dp.message(Command("surxondaryo"))
async def surxondaryo_tumanlari(message: Message):
    await message.answer("Surxondaryo viloyati tanlandi. Mana surxondaryo tumanlari👇👇👇", reply_markup=buttons.inline_surxondaryo_buttons)

@dp.message(Command("qashqadaryo"))
async def qashqadaryo_tumanlari(message: Message):
    await message.answer("Qashqadaryo viloyati tanlandi. Mana qashqadaryo tumanlari👇👇👇", reply_markup=buttons.inline_qashqadaryo_buttons)

@dp.message(Command("jizzax"))
async def jizzax_tumanlari(message: Message):
    await message.answer("Jizzax viloyati tanlandi. Mana jizzax tumanlari👇👇👇", reply_markup=buttons.inline_jizzax_buttons)






@dp.callback_query()
async def get_vil_call(call: CallbackQuery):
    data = call.data
    if data == "olmaliq":
        await call.message.answer("Toshkent viloyatining eng yirik sanoat shahri bo'lib, metallurgiya va boshqa og'ir sanoat tarmoqlari rivojlangan. Shuningdek, Olmaliqda temir va rangli metallar ishlab chiqarish o'ziga xos o'rin tutadi.")
    elif data == "chirchiq":
        await call.message.answer("Toshkent viloyatidagi eng yirik tumanlardan biri bo'lib, go'zal tabiati va tog'lari bilan mashhur. Foydalanuvchilar Chirchiqdagi dam olish joylariga sayohat qilishadi.")
    elif data == "bekabad":
        await call.message.answer("Bekabad Toshkent viloyatidagi sanoat tumanidir, asosan metallurgiya va qurilish sohalarida rivojlanmoqda.")
    elif data == "parkent":
        await call.message.answer("Parkent Toshkent viloyatidagi qishloq xo'jaligi va dam olish tumanlaridan biridir. Parkentda meva-sabzavotlar yetishtiriladi.")
    elif data == "yangiyol":
        await call.message.answer("Yangiyo'l Toshkent viloyatidagi katta tumanlardan bo'lib, uning aholisi asosan qishloq xo'jaligi bilan shug'ullanadi.")
    elif data == "samarqand":
        await call.message.answer("Samarqand O'zbekistonning tarixiy shaharlaridan biri, Registon maydoni va Shah-i-Zinda kabi yodgorliklarga ega.")
    elif data == "jomboy":
        await call.message.answer("Jomboy Samarqand viloyatining qishloq xo'jaligi tumanidir, paxta va g'alla ekinlari yetishtiriladi.")
    elif data == "kattaqorgon":
        await call.message.answer("Kattaqo'rg'on Samarqand viloyatining sanoat va qishloq xo'jaligi sohasida rivojlangan tumanidir.")
    elif data == "nurobod":
        await call.message.answer("Nurobod Samarqand viloyatining tog'li tumanlaridan biri bo'lib, tabiatni sevuvchilar uchun yaxshi dam olish joyidir.")
    elif data == "urgut":
        await call.message.answer("Urgut Samarqand viloyatining janubi-sharqisida joylashgan, meva va sabzavot yetishtirishda ixtisoslashgan tuman.")
    elif data == "andijon":
        await call.message.answer("Andijon viloyatining markazi, sanoat va savdo markazi sifatida tanilgan shahardir.")
    elif data == "asaka":
        await call.message.answer("Asaka Andijon viloyatining yirik sanoat tumanlaridan biri, paxta ekinlari va sanoat ishlab chiqarish rivojlangan.")
    elif data == "shahrihon":
        await call.message.answer("Shahrihon Andijon viloyatining qishloq xo'jaligi tumanidir, paxta va sabzavotlar yetishtiriladi.")
    elif data == "xojaobod":
        await call.message.answer("Xo'jaobod Andijon viloyatidagi eng rivojlangan tumanlardan biri, dehqonchilik va xizmat ko'rsatish sohalarida ixtisoslashgan.")
    elif data == "marhamat":
        await call.message.answer("Marhamat Andijon viloyatining qishloq xo'jaligi tumanlaridan biri bo'lib, asosan paxta va meva-sabzavotlar yetishtiriladi.")
    elif data == "fargona":
        await call.message.answer("Farg'ona O'zbekistonning yirik sanoat va qishloq xo'jaligi markazlaridan biridir.")
    elif data == "kokand":
        await call.message.answer("Kokand Farg'ona viloyatining eng qadimiy shahri, turizm va sanoat markazidir.")
    elif data == "quva":
        await call.message.answer("Quva Farg'ona viloyatining qishloq xo'jaligi tumanidir, paxta va g'alla ekinlari yetishtiriladi.")
    elif data == "rishton":
        await call.message.answer("Rishtan Farg'ona viloyatining kulolchilik bilan mashhur tumanidir.")
    elif data == "xonqa":
        await call.message.answer("Xonqa Farg'ona viloyatidagi eng yirik tumanlardan biri, sabzavotlar va mevalar yetishtiriladi.")
    elif data == "buxoro":
        await call.message.answer("Buxoro O'zbekistondagi eng qadimiy shaharlardan biri bo'lib, tarixiy obidalar va turizm markazi hisoblanadi.")
    elif data == "kogon":
        await call.message.answer("Kogon Buxoro viloyatining sanoat va savdo markazi bo'lib, paxta va g'alla ekinlari yetishtiriladi.")
    elif data == "romitan":
        await call.message.answer("Romitan Buxoro viloyatining qishloq xo'jaligi tumanidir, paxta yetishtirishda ixtisoslashgan.")
    elif data == "gijduvon":
        await call.message.answer("Gijduvan Buxoro viloyatining san'ati va kulolchilik bilan mashhur tumanidir.")
    elif data == "jondor":
        await call.message.answer("Jondor Buxoro viloyatining kichik tumanlaridan biri, asosan dehqonchilik bilan shug'ullanadi.")
    elif data == "navbahor":
        await call.message.answer("Navbahor Navoiy viloyatining yirik tumanlaridan biri, qishloq xo'jaligi bilan mashhur.")
    elif data == "zafarobod":
        await call.message.answer("Zafarobod Navoiy viloyatining tabiiy go'zalliklari bilan mashhur tumanidir.")
    elif data == "uchquduq":
        await call.message.answer("Uchkuduk Navoiy viloyatining sanoat tumanlaridan biri bo'lib, qishloq xo'jaligi va qurilish sektori rivojlangan.")
    elif data == "karmana":
        await call.message.answer("Karmana Navoiy viloyatining qishloq xo'jaligi tumanidir, paxta yetishtirish va boshqa ekinlar yetishtiriladi.")
    elif data == "nurota":
        await call.message.answer("Nurota Navoiy viloyatining tog'li hududi, tabiati bilan mashhur.")
    elif data == "namangan":
        await call.message.answer("Namangan viloyatining markazi, sanoat va qishloq xo'jaligi rivojlangan.")
    elif data == "chust":
        await call.message.answer("Chust Namangan viloyatining eng yirik tumanlaridan biri, meva-sabzavot yetishtirish bilan mashhur.")
    elif data == "pop":
        await call.message.answer("Pop Namangan viloyatining qishloq xo'jaligi tumanlaridan biri.")
    elif data == "tashkent":
        await call.message.answer("Tashkent Namangan viloyatining yuqori qismida joylashgan, agrar sanoat rivojlangan tuman.")
    elif data == "uychi":
        await call.message.answer("Uychi Namangan viloyatining kichik tumanlaridan biri.")
    elif data == "guliston":
        await call.message.answer("Guliston Sirdaryo viloyatining markazi bo'lib, sanoat va qishloq xo'jaligi rivojlangan.")
    elif data == "yangiyer":
        await call.message.answer("Yangiyer Sirdaryo viloyatining qishloq xo'jaligi tumanidir, sabzavotlar va mevalar yetishtiriladi.")
    elif data == "akaltyn":
        await call.message.answer("Akaltyn Sirdaryo viloyatining asosan qishloq xo'jaligi bilan shug'ullanuvchi tumanidir.")
    elif data == "sirdaryo":
        await call.message.answer("Sirdaryo viloyati Sirdaryo tumanini o'z ichiga oladi, paxta ekinlari va boshqa agrar sohalarda rivojlanmoqda.")
    elif data == "baytursunov":
        await call.message.answer("Baytursunov Sirdaryo viloyatining boshqa rivojlangan tumanlaridan biridir.")
    elif data == "urganch":
        await call.message.answer("Urgench Xorazm viloyatining markazi, turizm va sanoat markazidir.")
    elif data == "xazorasp":
        await call.message.answer("Xazorasp Xorazm viloyatining tumanlaridan biri bo'lib, paxta ekinlari va g'alla yetishtiriladi.")
    elif data == "yangibozor":
        await call.message.answer("Yangibozor Xorazm viloyatining tumanlaridan biri bo'lib, agrar soha rivojlanmoqda.")
    elif data == "shovol":
        await call.message.answer("Shovot Xorazm viloyatining o'ziga xos tumanlaridan biri.")
    elif data == "gurlan":
        await call.message.answer("Gurlan Xorazm viloyatidagi tuman bo'lib, tabiati va meva-sabzavot yetishtirish bilan mashhur.")
    elif data == "termez":
        await call.message.answer("Termez Surxondaryo viloyatining poytaxti, tarixiy va madaniy markaz.")
    elif data == "shirin":
        await call.message.answer("Shirin Surxondaryo viloyatining qishloq xo'jaligi tumanidir.")
    elif data == "boysun":
        await call.message.answer("Boysun Surxondaryo viloyatining tabiiy go'zalligi bilan mashhur tumanidir.")
    elif data == "uzun":
        await call.message.answer("Uzun Surxondaryo viloyatining eng rivojlangan tumanlaridan biri.")
    elif data == "jarqorgon":
        await call.message.answer("Jarqorgon Surxondaryo viloyatining yirik tumanlaridan biri bo'lib, agrar sohalarda rivojlanmoqda.")
    elif data == "karshi":
        await call.message.answer("Karshi Qashqadaryo viloyatining markazi, sanoat va qishloq xo'jaligi rivojlangan.")
    elif data == "shaxrisabz":
        await call.message.answer("Shahrisabz Qashqadaryo viloyatining tarixiy tumanidir, aholisi asosan qishloq xo'jaligi bilan shug'ullanadi.")
    elif data == "kitob":
        await call.message.answer("Kitob Qashqadaryo viloyatining tumanlaridan biri bo'lib, dehqonchilik va paxta ekinlari yetishtiriladi.")
    elif data == "dehqonobod":
        await call.message.answer("Dehqonobod Qashqadaryo viloyatining qishloq xo'jaligi tumanidir.")
    elif data == "miskin":
        await call.message.answer("Miskin Qashqadaryo viloyatining rivojlangan tumanlaridan biri, dehqonchilik va sabzavotlar yetishtiriladi.")
    elif data == "jizzax":
        await call.message.answer("Jizzax viloyati O'zbekistonning eng rivojlangan tumanlaridan biridir, qishloq xo'jaligi va sanoat bo'yicha ixtisoslashgan.")
    elif data == "zarafshan":
        await call.message.answer("Zarafshan Jizzax viloyatining qadimiy shahri, tabiiy go'zalligi bilan mashhur.")
    elif data == "arnasoy":
        await call.message.answer("Arnasoy Jizzax viloyatining tabiati va meva-sabzavot yetishtirish bilan mashhur tumanidir.")
    elif data == "zafarabad":
        await call.message.answer("Zafarabad Jizzax viloyatining rivojlangan tumanlaridan biri, sanoat va qishloq xo'jaligi sohasida yaxshi natijalarga ega.")
    elif data == "gallaorol":
        await call.message.answer("G'allaorol Jizzax viloyatining yirik tumanlaridan biri, g'alla ekinlari yetishtiriladi.")




async def main() -> None:
    bot = Bot(token=TOKEN, default=DefaultBotProperties(parse_mode=ParseMode.HTML))
    await dp.start_polling(bot)
if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, stream=sys.stdout)
    asyncio.run(main())