1. Claude ilk LLM Uygulamasi    
    1. Proje klasör yapisinin olusturulmasi
    2. Python Sanal Ortaminin Hazirlanmasi
    python -m venv venv
    venv\Scripts\activate
    3. Gerekli Kütüphanelerin Kurulmasi
    pip install -r requirements.txt
    pip list
    4. API Key ayarlari ve .env dosyasinin ayarlanmasi
    5. Langchain ile Claude Modelinin Tanimlanmasi
    6. Claude Cagrisinin Yapilmasi
    python -m app.main
    7. System Prompt ve User Prompt Kullanimi
    8. Prompt Template olusturulmasi
    9. Basit LLM zincirinin calistirilmasi
    request_prompt = llm
2. Talep Analiz Ajani Gelistirme (Ajan 1)
    1. Örnek kullanici taleplerinin hazirlanmasi
    2. Talep türü analizinin yapilmasi
    3. Aciliyet seviyesi analizi
    4. Duygu durumu analizi
    5. JSON formatinda analiz ciktisini üretme
    6. Talep analiz ajaninin test edilmesi
3. Müsteri ve Operasyon Ajani Gelistirme (Ajan 2)
    1. Örnek Müsteri Verisisin Hazirlanmasi
    2. Müsteri bilgisi sorgulama fonksiyonu
    3. Paket bilgisi sorgulama fonksiyonu
    4. Bölgesel ariza kontrol fonksiyonu
    5. Ticket olusturma fonksiyonu
    6. Müsteri ve operayon ajaninin tool kullanilarak calistirilmasi
4. RAG ile Bilgi Ajani Gelistirme (Ajan 3)
    1. Bilgi Dokümanlarinin hazirlanmasi
    2. Dokümanlarin parcalanmasi
    3. Embedding modelinin tanimlanmasi
    4. FAISS vector store olusturulmasi
    5. FAISS üzerinden benzer dokümanlarin getirilmesi (retriever.py) 
    6. Retrieve Edilen Bilgilerin Prompt'a Eklenmesi 
    Retrieve edilen bilgi parçaları context olarak Claude prompt'una eklenerek RAG tabanlı cevap üretme akışı oluşturulur.
    Bu derste FAISS üzerinden getirilen bilgi parcalarini claude'un prompt'una kontext olarak ekledik ve REG destekli bilgi ajanimizi olusturduk.  
    (tools -> prompts.py'de degisiklik,  agents -> knowledge_agent olustur ve degistir)
    7. REG Destekli Bilgi Ajaninin Test Edilmesi
    Farklı sorular üzerinden Bilgi Ajanının doğru dokümanları bulup bu içeriklerden cevap üretmesi test edilir.
    (Degisiklik: tools-> main.py)
5. Merkezi Ajan ve Cok Ajanli Yapinin Kurulmasi
    1. Merkezi Ajanin Görevinin Tanimlanmasi
    Uzman ajanlardan gelen sonuçları değerlendirecek ve kullanıcıya nihai cevabı oluşturacak Merkezi Ajanın görevi tanımlanır.
    (Olusturma: graph-> central_prompt.py)
    2. LangGraph State Yapisinin Olusturulmasi
    LangGraph icerisindeki ajanlarin bilgi paylasacagi ortak bir state yapisi olusturacagiz. Kullanici talebi ve her ajanin ürettigi sonuc bu State icerisinde tutulacak. LangGraph'ta notlar ortak State'i okuyabilir ve yalnizca degistirkleri alanlari geri döndürebiliyorlar. 
    Kullanıcı talebi ve uzman ajan sonuçlarının akış boyunca paylaşılmasını sağlayacak ortak LangGraph State yapısı oluşturulur.
    Cok ajanli sistem icerisindeki bütün ajanlarin sonuclarini tasiyacak olan LangGraph State yapisini olusturduk
    (Degisiklik: requirements.txt, Olustur: graph-> state.py)
    3. Talep Analiz Ajaninin Akisa Eklenmesi
    Daha önce geliştirdiğimiz Talep Analiz Ajanı bir LangGraph node'u haline getirilerek çok ajanlı akışa bağlanır.
    Mevcut Talep Analizi ajanimizi LangGraph Node'a ekleyip, Node haline getiriyoruz. 
    (Degisiklik: requirements.txt, Olustur: graph-> nodes.py)
    4. Müsteri ve Operasyon Ajaninin Akisa Eklenmesi
    Tool kullanan Müşteri ve Operasyon Ajanı LangGraph üzerinden çağrılabilecek bir node olarak sisteme eklenir.
    Müsteri ve Operasyon Ajanlarini Node olarak ekliyoruz
    (Degisiklik: graph-> nodes.py)
    5. REG Bilgi Ajaninin Akisa Eklenmesi
    RAG destekli Bilgi Ajanı çok ajanlı akışın gerektiğinde başvurabileceği uzman bir node haline getirilir.
    (Degisiklik: graph-> nodes.py)
    6. Claude Managed Agent'in Harici Ajan Olarak Akisa Eklenmesi
    Teknik loglar üzerinde daha uzun ve detaylı inceleme yapan Kök Neden Analizi Ajanı Claude Managed Agent olarak oluşturulur ve LangGraph'a bağlanır.
    Cok adimli teknik incelemeler (kök neden analizi icin) Claude Managed Agaent olusturuyoruz ve Harici Ajanimizi akisa ekliyoruz. 
    Teknik loglar üzerinde daha uzun ve detaylı inceleme yapan Kök Neden Analizi Ajanı Claude Managed Agent olarak oluşturulur ve LangGraph'a bağlanır.
    (Degisiklik: .env, requirements.txt, graph-> nodes.py Olustur: _pycache_-> diagnostic_logs_py, scripts-> setup_managed_agent.py, agents-> root_cause_managed_agent.py)
    7. Ajanlar Arasi Yönlendirme ve Akisin Olusturulmasi (Node'lari LangGraph icerisinde birbirine bagliyoruz)
    Talep türüne göre hangi uzman ajanın çalışacağını belirleyen node, edge ve conditional routing yapıları oluşturulur.
    Hangi talepte hangi talepte hangi uzman ajanin calistirilacagini belirleyen LangGraph yönlendirme, yani Orchestration kismini yapiyoruz. 
    Node'larimizi tanimliyor, sonrasinda Node'lar arasindaki gecisleri (edge'leri) tanimladik. Yani uzman ajanlarimizi LangGraph icerisinde birbirine bagladik ve talep türüne göre conditional routing olusturduk. 
    Ajanlar arasi yönlendirme ve akisin olusturulmasi islemlerini gerceklestiriyoruz. 
    (Olustur: graph-> workflow.py)
    8. Merkezi Ajan ile Final Cevap ve Yönetici Özetinin Üretilmesi
    Uzman ajanlardan gelen sonuçlar Merkezi Ajanda birleştirilerek kullanıcı için final cevap ve yöneticiler için kısa bir özet oluşturulur.
    Yedinci maddede olusturmus oldugumuz Yönlendirme ve Akisin en sonuna merkezi ajan yapisini ekliyoruz. 
    Bütün uzman ajanlardan gelen sonuclari merkezi ajan üzerinden tek bir final cevaba dönüstürüyoruz. 
    Uzman ajanlardan State icerisinde toplanan sonuclari merkezi ajanimiza gönderiyoruz, merkezi ajanimiz da kullaniciya final cevabini veriyor. 
    Merkezi Ajan ile final cevabimizi ve yönetici özetini olusturma sürecini implement ediyoruz. 
    Kullanici cevabi ve yönetici özeti ayri alanlarda üretmeye basladik. 
    (Degisiklik: graph-> nodes.py Olustur: graph-> final_schema.py, agents-> central_agent.py)
    9. Cok Ajanli Akisin Uctan Uca Test Edilmesi
    Kullanıcı talebinin sisteme girişinden final cevabın oluşmasına kadar tüm çok ajanlı LangGraph akışı tek senaryo üzerinde test edilir.
    Cok ajanli akisin uctan uca test edilmesini gerceklestiriyoruz. 
    Cok ajanli sistemi tek bir kullanici talebiyle uctan uca calistiriyoruz. 
    (Sifirdan yaz: tools-> main.py)
6. Streamlit ile Frontend Gelistirme
    1. Talep Giris Ekraninin Tasarlanmasi
    Kullanıcının müşteri talebini yazıp gönderebileceği sade bir Streamlit giriş ekranı oluşturulur.
    Müsteri talebini yazip gönderebilecegimiz bir streamlit arayüzünün tanimlanmasi
    (Degisiklik: requirements.txt, Olustur: streamlit_app.py)
    2. Backend API'e istek gönderilmesi
    Streamlit üzerinden girilen kullanıcı talebi FastAPI `/analyze` endpoint'ine gönderilir ve backend'den dönen ajan sonuçları frontend'e alınır.
    Streamlit üzerinden girilen kullanici talebini fastAPI backend'e gönderip ajan sonuclarini frontende aliyoruz. 
    Backend API istek gönderilmesi islemini gerceklestiriyoruz. 
    (Degisiklik: streamlit_app.py)
7. Uygulamayi Canliya Alma
    1. GitHub, Repo ve Deployment dosyalarinin hazirlanmasi
    (Olustur: frontend, frontend-> requirements.txt, Degistir: .gitignore)
    
    
    
    Environment Variables Ayarlarinin Yapilmasi ve Deployment


    2. 

