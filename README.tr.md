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

## Paketleme ve test

Depo kökünde Python 3.10 veya daha yeni bir sürümle çalıştır. Ek paket gerekmez.

```sh
python -m unittest discover -s tests -v
python tools/build.py
```

Çıktılar `dist/roblox-game-director.zip` ve `dist/studio.md` dosyalarıdır. Otomatik testler paketi ve yerel bağlantıları denetler. Davranışı ayrıca [örnek isteklerle](tests/scenarios.md) sınayabilirsin. Bir katkı yaparken sorunu ortaya çıkaran kısa bir istek, gözlem ve yeniden deneme adımı ekle.

Bağımsız bir topluluk projesidir. [MIT lisansı](LICENSE) ile dağıtılır.
