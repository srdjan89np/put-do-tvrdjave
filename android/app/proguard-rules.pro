# Pravila za R8 (smanjivanje i skraćivanje koda u izdanju).
# Igra (index.html) poziva Android preko JavaScript mostova AndroidAds, AndroidNet i AndroidScreen.
# R8 ne vidi te pozive iz JavaScript-a, pa bi bez ovih pravila obrisao ili preimenovao metode mostova.
-keepattributes JavascriptInterface
-keepattributes *Annotation*
-keepclassmembers class * {
    @android.webkit.JavascriptInterface <methods>;
}
-keep class rs.vojinvukasin.tvrdjava.MainActivity$* { *; }

# Čitljiviji izveštaji o rušenju u Play konzoli (broj linije u kodu).
-keepattributes SourceFile,LineNumberTable
-renamesourcefileattribute SourceFile
