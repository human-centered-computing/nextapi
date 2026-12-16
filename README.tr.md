# NextAPI
NextLife modüllerinin geliştirici kataloğu. [Modül dizini](docs/catalog.md), [NextAI kullanım kılavuzu](docs/nextai.md), [OpenAPI sözleşmesi](openapi/nextai-gateway.json) ve [NextShield taslağı](docs/nextshield.md).

Kataloğa girmek, API’nin canlıda veya anonim erişime açık olduğu anlamına gelmez. Aynı ağ zorunlu değildir; ağ erişimi, HTTPS/TLS, kimlik ve yetki doğrulaması ayrı kontrollerdir. Özellikle TLS’in nerede sonlandığını ve servisler arası yolun ayrıca şifrelenip şifrelenmediğini kurulumda doğrulayın. Örnekler sentetiktir; gizli anahtarlar ve iç ağ bilgileri bu depoya eklenmez.

## Yerel API ön testi

NextLife portal girişi [NextAPI](http://nextlife.localhost/nextapi). Aşağıdaki ayrı araç yalnız yerel geliştirici ön testi içindir.

`./playground/start-local.command` çalıştırın ve [127.0.0.1:8794](http://127.0.0.1:8794/)
adresini açın. Dokümanların yanındaki doldurulmuş sentetik JSON düzenlenebilir; bu
örnekler yazılmaz veya ağa gönderilmez. Ayrı canlı düğmeler yalnız sabit yerel
adreslere kimliksiz GET isteği yapar ve gerçek HTTP durumunu gösterir. NextAI 401
sağlayıcının çalıştığını, NextShield 503 maskelemenin çalıştığını göstermez.
