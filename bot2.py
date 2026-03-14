import discord
from discord.ext import commands
import os  # Bilgisayardaki dosya yollarını yönetmek için gerekli

# Bot yapılandırması
intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix=".", intents=intents)

# Resimlerin bulunduğu klasörün yolu (main.py ile aynı yerdeki 'resimler' klasörü)
# Bu satır, kodun çalıştığı klasörü otomatik bulur ve 'resimler' ekler.
RESIM_KLASORU = os.path.join(os.path.dirname(__file__), 'resimler')

# --- OYUN KOMUTLARI SINIFI ---
class Oyunlar(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    async def yerel_resimli_embed_gonder(self, ctx, baslik, aciklama, renk, dosya_adi):
        """
        Yerel bir resmi Embed ile göndermek için yardımcı fonksiyon.
        Kod tekrarını önler.
        """
        dosya_yolu = os.path.join(RESIM_KLASORU, dosya_adi)

        # Dosyanın var olup olmadığını kontrol et (hata almamak için)
        if not os.path.exists(dosya_yolu):
            await ctx.send(f"❌ Hata: `{dosya_adi}` resmi belirtilen klasörde bulunamadı.")
            return

        # 1. Bilgisayardaki dosyayı discord.File olarak aç
        # 'attachment://' kısmı Discord'a bu dosyanın mesaja eklendiğini bildirir.
        discord_dosya = discord.File(dosya_yolu, filename=dosya_adi)

        # 2. Embed'i oluştur
        embed = discord.Embed(
            title=baslik,
            description=aciklama,
            color=renk
        )
        # Resim kaynağı olarak eklediğimiz dosya adını belirtiyoruz
        embed.set_image(url=f"attachment://{dosya_adi}")

        # 3. Hem dosyayı hem de embed'i aynı anda gönder
        await ctx.send(file=discord_dosya, embed=embed)


    @commands.command()
    async def valorant(self, ctx):
        """Valorant hakkında bilgi verir (Yerel Resim)"""
        await self.yerel_resimli_embed_gonder(
            ctx,
            "Valorant",
            "Riot Games tarafından geliştirilen, yeteneklerin ve silah becerisinin birleştiği 5v5 taktiksel FPS oyunu." \
            "Her karakterin kendine özgü yetenekleriyle takım stratejisi ve bireysel becerilerin ön planda olduğu rekabetçi bir deneyim sunar." \
            "Valorant, hızlı tempolu oyun yapısı ve derin taktiksel seçenekleriyle dünya çapında milyonlarca oyuncuyu kendine çekmiştir.",
            discord.Color.red(),
            "valorant.jpg" # 'resimler' klasöründeki dosya adı
        )

    @commands.command()
    async def minecraft(self, ctx):
        """Minecraft hakkında bilgi verir (Yerel Resim)"""
        await self.yerel_resimli_embed_gonder(
            ctx,
            "Minecraft",
            "Sonsuz bir dünyada bloklarla dilediğin her şeyi inşa edebildiğin, hayatta kalma ve yaratıcılık tabanlı blok oyunu." \
            "Survival modunda kaynak toplayarak hayatta kalmaya çalışırken, Creative modunda sınırsız blokla istediğin yapıları inşa edebilirsin." \
            "Ayrıca online serverlarda arkadaşlarınla birlikte oynayabilir, macera haritaları keşfedebilir ve kendi dünyanı yaratabilirsin.",
            discord.Color.green(),
            "minecraft.png" # Uzantıya dikkat (.png olabilir)
        )

    @commands.command()
    async def lol(self, ctx):
        """LoL hakkında bilgi verir (Yerel Resim)"""
        await self.yerel_resimli_embed_gonder(
            ctx,
            "League of Legends",
            "Dünyanın en çok oynanan MOBA oyunu. Strateji, takım çalışması ve yüzlerce şampiyon seçeneği!" \
            "5v5 haritalarda rakip takımın Nexus'unu yok etmeye çalışırken, her şampiyonun kendine özgü yetenekleriyle takımına katkıda bulunabilirsin." \
            "League of Legends, rekabetçi sahnesi ve sürekli güncellenen içeriğiyle milyonlarca oyuncuyu kendine çekmeye devam ediyor.",
            discord.Color.blue(),
            "lol.jpg"
        )

    @commands.command()
    async def cs2(self, ctx):
        """CS2 hakkında bilgi verir (Yerel Resim)"""
        await self.yerel_resimli_embed_gonder(
            ctx,
            "Counter-Strike 2",
            "FPS türünün atası sayılan serinin en yeni ve gelişmiş versiyonu. Taktiksel derinlik ve rekabetin zirvesi." \
            "Counter-Strike 2, klasik haritaların yenilenmiş versiyonları ve yeni oyun modlarıyla oyunculara hem nostaljik hem de modern bir deneyim sunuyor." \
            "Rekabetçi sahnesi ve sürekli güncellenen içeriğiyle CS2, dünya çapında milyonlarca oyuncunun favori FPS oyunu olmaya devam ediyor.",
            discord.Color.orange(),
            "cs2.jpg"
        )

    @commands.command()
    async def roblox(self, ctx):
        """Roblox hakkında bilgi verir (Yerel Resim)"""
        await self.yerel_resimli_embed_gonder(
            ctx,
            "Roblox",
            "Sadece bir oyun değil, milyonlarca kullanıcının kendi oyunlarını yarattığı devasa bir oyun platformu." \
            "Roblox'ta farklı türlerde oyunlara katılabilir, arkadaşlarınla oynayabilir ve hatta kendi oyunlarını yaparak topluluğa sunabilirsin." \
            "Çocuklardan yetişkinlere kadar geniş bir oyuncu kitlesine hitap eden Roblox, yaratıcılığın sınırlarını zorlayan ve sosyal etkileşimi teşvik eden bir platformdur.",
            discord.Color.light_gray(),
            "roblox.jpg"
        )

    @commands.command()
    async def rdr2(self, ctx):
        """RDR2 hakkında bilgi verir"""
        await self.yerel_resimli_embed_gonder(
            ctx,
            "Red Dead Redemption 2",
            "Vahşi Batı'nın son günlerinde Arthur Morgan ve çetesinin hayatta kalma mücadelesini anlatan bir sanat eseri." \
            "Red Dead Redemption 2, detaylı açık dünyası, derin karakter gelişimi ve etkileyici hikayesiyle oyuncuları büyüleyen bir aksiyon-macera oyunudur." \
            "Oyuncular, zengin bir hikaye deneyimi yaşarken aynı zamanda geniş bir açık dünyada keşif yapabilir, görevleri tamamlayabilir ve çeşitli aktivitelerle vakit geçirebilirler.",
            discord.Color.dark_red(),
            "rdr2.jpg"
        )

    @commands.command()
    async def fifa(self, ctx):
        """FIFA 26 / FC 26 hakkında bilgi verir"""
        await self.yerel_resimli_embed_gonder(
            ctx,
            "EA Sports FC 26 (FIFA 26)",
            "Dünyanın en popüler futbol simülasyonu! 2026 Dünya Kupası modları, yenilenmiş Ultimate Team kartları ve sahadaki her hareketi gerçeğe dönüştüren HyperMotion V teknolojisiyle futbol heyecanı dorukta." \
            "EA Sports FC 26, gerçekçi grafikleri, geliştirilmiş yapay zekası ve zengin içerikleriyle futbolseverlere unutulmaz bir oyun deneyimi sunuyor. Hem tek oyunculu hem de çok oyunculu modlarda futbolun keyfini çıkarın!" \
            "Ayrıca, kendi oyuncu kariyerinizi oluşturabileceğiniz ve dünya çapında takımlara giderek futbolun zirvesine ulaşmaya çalışabileceğiniz Kariyer Modu da mevcut.",
            discord.Color.dark_green(),
            "fifa26.jpg" # Resimler klasöründeki dosya adı
        )
# Bot hazır olduğunda çalışacak kısım
@bot.event
async def on_ready():
    # Eğer 'resimler' klasörü yoksa otomatik oluştur (resimleri içine sen atmalısın)
    if not os.path.exists(RESIM_KLASORU):
        os.makedirs(RESIM_KLASORU)
        print(f"⚠️ 'resimler' klasörü oluşturuldu. Lütfen resimlerinizi bu klasöre atın.")

    await bot.add_cog(Oyunlar(bot))
    print(f"{bot.user.name} yerel resim desteğiyle çevrimiçi!")
