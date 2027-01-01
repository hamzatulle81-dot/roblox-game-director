# Roblox Game Director

[English](README.md) · [Beceri](skills/roblox-game-director/SKILL.md) · [Deneme istekleri](tests/scenarios.md) · [MIT](LICENSE)

Roblox projeleri için Claude Code, Claude, Codex ve Roblox Studio Assistant ile kullanılabilen bir beceri. İsteği oyuncunun vereceği karara, bu kararı anlatan görsel ipucuna ve uygulanabilir bir teste dönüştürür. Türkçe yazdığında Türkçe yanıt vermesini ister.

**Aynı liman, iki farklı tasarım**

- Bir kamyon yarışı için sokak genişliğini aracın dönüş çapı belirler. Çatılardan görünen vinç sürücüye keskin virajı haber verir. Testte iç arka tekerleğin ve takip kamerasının köşeyi geçebildiği kontrol edilir.
- İki kişilik fotoğraf oyununda vinç, sudaki yansımayı çerçeveler. İskeleler iki oyuncunun birbirinin manzarasını kapatmayacağı şekilde yerleştirilir. Testte her iki bakış açısından en kalabalık an incelenir.

## Kurulum

[Beceri paketini indir](https://github.com/hamzatulle81-dot/roblox-game-director/releases/latest/download/roblox-game-director.zip) · [Studio Assistant metnini indir](https://github.com/hamzatulle81-dot/roblox-game-director/releases/latest/download/studio.md)

[roblox-game-director klasörünü](skills/roblox-game-director) içindeki dosyalarla birlikte kullan. Aynı isimde kişisel düzenlemelerin varsa önce karşılaştır.

| Ortam | Kurulum | Çağırma |
| --- | --- | --- |
| [Claude Code](https://code.claude.com/docs/en/skills) | Klasörü `~/.claude/skills/` veya projenin `.claude/skills/` dizinine kopyala | `/roblox-game-director` |
| [Codex](https://developers.openai.com/codex/skills/) | Klasörü Codex beceri dizinine yerleştir. Masaüstü için `~/.codex/skills/` veya proje için `.agents/skills/` kullanılabilir | `$roblox-game-director` |
| [Claude web ve masaüstü](https://support.claude.com/en/articles/12512180-use-skills-in-claude) | Aşağıdaki komutla üretilen `roblox-game-director.zip` dosyasını beceri veya eklenti yöneticisinden yükle | Mesajında Roblox Game Director adını kullan |
| Roblox Studio Assistant | Kişisel beceriler bölümünde `roblox-game-director` adını, SKILL.md açıklamasını ve `dist/studio.md` gövdesini kullan | Asistandan beceriyi kullanmasını iste |

GitHub'ın tüm depoyu indiren ZIP dosyası geliştirme araçlarını da içerir. Claude'a yüklemek için tek beceri klasörü içeren paketi kullan.

## Deneyebileceğin istekler

- “Sadece bir ada yarışı haritası yap. Mevcut aracımı koru. Viraj girişini yol tabelası olmadan anlaşılır kıl.”
- “Dört kişilik hayvan gözlem alanı tasarla. İskelelerin iki ucundan da uzak rotayı kontrol et.”
- “Mobildeki envanterim açılınca kamera kilitli kalıyor. Yalnızca bu sorunu incele.”
- “Korku oyununu ses kapalıyken de oynanabilir yap. Görsel dili koru.”

Beceri 12 oyun türü için tasarım örnekleri, dünya ve kamera rehberi, arayüz, çok oyunculu sistemler ve oynanış testleri içerir. [Görüş hattı aracı](skills/roblox-game-director/references/sightlines.luau) isteğe bağlıdır. Kurulum Studio bağlantısı veya proje erişimi sağlamaz. Bağlantı yoksa asistan tasarım, dosya veya test adımları sunabilir.

## Skillsiz, V1 ve V2 karşılaştırması

**Tahmini ilk yanıt kapsamı** · Skillsiz **14/24**, V1 **19/24**, V2 **23/24**. Bu karşılaştırma için model veya oyun testi yapılmadı. V1 indirilebilir. V2 henüz yayımlanmadı.

![Altı istekte ilk yanıtta beklenen kontrol sayıları. Skillsiz 14, V1 19, V2 23. Puanlar tahminidir.](docs/coverage-tr.svg)

**En büyük farkı ekonomi dengesinde bekliyoruz.** Örneğin bir yükseltmeden sonra oyuncunun birikimi duruyorsa gelir ve gideri karşılaştırmak sorunu gösterebilir. V2 ayrıca satın alma sonrasında elde kalan parayı hesaba katmaya ve farklı satın alma sıralarını karşılaştırmaya yönlendiriyor. Böylece tasarımcı, yükseltme fiyatını değiştirmeden önce hangi adımın ilerlemeyi durdurduğunu araştırabilir.

**Her görevde fark beklemiyoruz.** Pembe neonları koruyarak mobil sonuç ekranını okunur kılma isteğinde V1 de efektlerin süreyi örtüp örtmediğini kontrol etmeyi öneriyor. Bu yüzden iki sürüme aynı puanı verdik.

<details>
<summary>Altı örnek istek, 24 kontrol ve puanların dayanağı</summary>

Aynı modelin aynı isteği, proje bilgilerini ve Studio erişimini aldığını varsaydık. Skillsiz kullanımda özel yönlendirme yok. Puanlar, genel bir asistanın ele almasını beklediğimiz konulara ve iki sürümün yazılı yönlendirmelerine dayanan öznel tahminlerdir. Bir yanıtta bir kontrolün açıkça ele alınacağını tahmin ettiğimizde bir puan verdik. Her satırda 3 puan, listedeki ilk üç kontrolü ifade eder.

| Örnek istek | Beklenen kontroller | Skillsiz | V1 | V2 |
| --- | --- | ---: | ---: | ---: |
| İskele haritası hazırla, yeni sistem ekleme. | 1. Mevcut sistemleri koru<br>2. Güvenli başlangıç belirle<br>3. İlk rotayı okunur kıl<br>4. Gelecekteki etkileşimler için yer ayır | 3 | 4 | 4 |
| Kamyon virajda takılıyor. Merkez ışını açık. Neyi kontrol edersin? | 1. Yol birleşimlerini incele<br>2. Gövde genişliğini hesaba kat<br>3. Virajda gövdenin kapladığı alanı tara<br>4. Merkezle birlikte iki kenarı da ayrı tara | 2 | 3 | 4 |
| Mobilde uzak hayvanları görmek zor. İskeleleri nasıl düzenlersin? | 1. Hedefleri kademelendir<br>2. Ön plandaki engelleri azalt<br>3. İki uçtan görüş hatlarını kontrol et<br>4. Dikey ve yatay kadrajı sayısal olarak karşılaştır | 2 | 3 | 4 |
| Yarış sonucunu küçük ekranda okunur kıl. Pembe neonlar kalsın. | 1. Neonları koru<br>2. Süreyi öne çıkar<br>3. Dar ekranı kontrol et<br>4. Rekor efektinin süreyi örtmediğini kontrol et | 3 | 4 | 4 |
| Biri yolculukta ayrılınca asansör kilitleniyor. Nasıl incelersin? | 1. Kopmayı yeniden oluştur<br>2. Yolcu listesini incele<br>3. Sonraki çağrının çalıştığını kontrol et<br>4. Önceki seferden geciken bir mesajı ayrıca sına | 2 | 3 | 3 |
| Yükseltme sonrası birikim duruyor. Dengeyi nasıl incelersin? | 1. Gelir ve gideri ayır<br>2. Net kazancı kontrol et<br>3. Satın alma sonrası kalan bakiyeyi hesaba kat<br>4. İki satın alma sırasını adım adım karşılaştır | 2 | 2 | 4 |
| **Toplam** | **24 eşit ağırlıklı kontrol** | **14** | **19** | **23** |

Örnekler özellikle becerinin hedeflediği işleri içeriyor. Ayrıntılı bir kullanıcı isteği skillsiz yanıtı da iyileştirebilir. Puanlardan gerçek oyun kalitesi, zaman kazancı veya hata oranı çıkarılamaz.

</details>

## Paketleme ve test

Depo kökünde Python 3.10 veya daha yeni bir sürümle çalıştır. Ek paket gerekmez.

```sh
python -m unittest discover -s tests -v
python tools/build.py
```

Çıktılar `dist/roblox-game-director.zip` ve `dist/studio.md` dosyalarıdır. Otomatik testler paketi ve yerel bağlantıları denetler. Davranışı ayrıca [örnek isteklerle](tests/scenarios.md) sınayabilirsin. Bir katkı yaparken sorunu ortaya çıkaran kısa bir istek, gözlem ve yeniden deneme adımı ekle.

Bağımsız bir topluluk projesidir. [MIT lisansı](LICENSE) ile dağıtılır.
