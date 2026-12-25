"use strict";(()=>{var Pa=[{id:"green",title:"Ye\u015Fil",hex:1077310},{id:"burgundy",title:"Bordo",hex:8000550},{id:"navy",title:"Lacivert",hex:1522296},{id:"purple",title:"Mor",hex:4989808},{id:"teal",title:"Turkuaz",hex:813680},{id:"charcoal",title:"Antrasit",hex:3948614}],Ia=[{id:"walnut",title:"Ceviz",hex:5911064,dark:2888967,light:11036207},{id:"mahogany",title:"Maun",hex:6954770,dark:3410437,light:11553324},{id:"oak",title:"Me\u015Fe",hex:11039804,dark:7029017,light:14528626},{id:"ebony",title:"Abanoz",hex:2366489,dark:657158,light:6179392}],Th=[{id:"classic",title:"Klasik"},{id:"star",title:"Sel\xE7uklu"},{id:"scales",title:"Dalga"},{id:"plain",title:"Sade"}],ka=[{id:"red",title:"K\u0131rm\u0131z\u0131",hex:10228768,dark:6162448},{id:"blue",title:"Mavi",hex:1785734,dark:794442},{id:"green",title:"Ye\u015Fil",hex:1335354,dark:537630},{id:"purple",title:"Mor",hex:5580922,dark:2953541},{id:"black",title:"Siyah",hex:2763312,dark:921105}],wh=[{id:"classic",title:"Klasik"},{id:"large",title:"B\xFCy\xFCk Rakam"},{id:"fourColor",title:"D\xF6rt Renk"}],Ca={felt:"green",wood:"walnut",pattern:"classic",back:"red",face:"classic",volume:.8,voices:!0,argo:!0,kufur:!0},mr=(i,e)=>i.find(t=>t.id===e)??i[0],Ah="ev-kiraathanesi";function Rh(){try{return{...Ca,...JSON.parse(localStorage.getItem(Ah)??"{}")}}catch{return{...Ca}}}function La(i){try{localStorage.setItem(Ah,JSON.stringify(i))}catch{}}var Si=[{id:"tea",title:"\u0130nce Belli \xC7ay",detail:"Tav\u015Fan kan\u0131, demi yerinde",price:3,kind:"drink"},{id:"oralet",title:"Oralet",detail:"Portakall\u0131, \xE7ocuklu\u011Fun tad\u0131",price:4,kind:"drink"},{id:"simit",title:"Simit",detail:"Susam\u0131 bol, \xE7\u0131t\u0131r \xE7\u0131t\u0131r",price:5,kind:"food"},{id:"coffee",title:"T\xFCrk Kahvesi",detail:"Orta \u015Fekerli, k\xF6p\xFCkl\xFC",price:6,kind:"drink"},{id:"gazoz",title:"Gazoz",detail:"Buz gibi, \u015Fi\u015Fede",price:6,kind:"drink"},{id:"toast",title:"Ka\u015Farl\u0131 Tost",detail:"Ka\u015Far\u0131 uzar, elini yakar",price:9,kind:"food"},{id:"round",title:"Masaya \xC7ay",detail:"Rakiplere ikram, g\xF6n\xFCl al\u0131r",price:10,kind:"round"},{id:"nazar",title:"Nazar Boncu\u011Fu",detail:"Pi\u015Fti yiyene birebir",price:25,kind:"keepsake"},{id:"tespih",title:"Kehribar Tespih",detail:"S\u0131ra beklerken \xE7ekersin",price:45,kind:"keepsake"},{id:"sugarBowl",title:"Pirin\xE7 \u015Eekerlik",detail:"Ustalar\u0131n masas\u0131nda durur",price:70,kind:"keepsake"},{id:"samovar",title:"Kendi Semaverin",detail:"Mahallede bir tek sende",price:150,kind:"keepsake"}],Ph=i=>Si.find(e=>e.id===i),si=4,Ih=i=>({parts:i,total:i.reduce((e,t)=>e+t.amount,0)}),hc=(i,e)=>Math.floor(i/10)*(e===4?2:1),dc=i=>i*4;function kh(i,e,t,n){let s=[{title:"Oyunu ald\u0131n",amount:hc(i,e)}];return t&&s.push({title:`${t} pi\u015Fti bah\u015Fi\u015Fi`,amount:t}),n&&s.push({title:`${n} valeli pi\u015Fti bah\u015Fi\u015Fi`,amount:n*3}),Ih(s)}var Lh=i=>Ih([{title:`${i} elin sonunda masa senin`,amount:dc(i)}]),Ch="kiraathane:kese",Na=class{balance=10;keepsakes=[];paid=[];constructor(){try{let e=JSON.parse(localStorage.getItem(Ch)??"null");if(!e)return;typeof e.balance=="number"&&e.balance>=0&&(this.balance=Math.floor(e.balance)),Array.isArray(e.keepsakes)&&(this.keepsakes=Si.filter(t=>t.kind==="keepsake"&&e.keepsakes.includes(t.id)).map(t=>t.id)),Array.isArray(e.paid)&&(this.paid=e.paid.map(String))}catch{}}earn(e,t){return this.paid.includes(t)?!1:(this.balance+=e,this.paid=[...this.paid,t].slice(-20),this.save(),!0)}buy(e){return this.balance<e.price||this.keepsakes.includes(e.id)?!1:(this.balance-=e.price,e.kind==="keepsake"&&this.keepsakes.push(e.id),this.save(),!0)}save(){try{localStorage.setItem(Ch,JSON.stringify({balance:this.balance,keepsakes:this.keepsakes,paid:this.paid}))}catch{}}};var Da=class{constructor(e,t){this.code=e;this.handlers=t;this.key=`kiraathane:${e}`,this.socket=io("/kiraathane"),this.socket.on("connect",()=>{t.link(!0),this.join()}),this.socket.on("disconnect",()=>{this.over||t.link(!1)}),this.socket.on("durum",n=>{this.over||t.state(n)}),this.socket.on("an",n=>{this.over||t.moment(n)}),this.socket.on("cikarildin",()=>this.close("Masadan kald\u0131r\u0131ld\u0131n."))}code;handlers;socket;name="";over=!1;key;close(e){this.over||(this.over=!0,this.handlers.closed(e))}get token(){try{return localStorage.getItem(this.key)}catch{return this.fallback}}set token(e){this.fallback=e;try{e?localStorage.setItem(this.key,e):localStorage.removeItem(this.key)}catch{}}fallback=null;setName(e){this.name=e,this.socket.connected&&this.join()}join(){if(!this.over){if(!this.token&&!this.name)return this.handlers.needName(null);this.socket.emit("katil",{kod:this.code,jeton:this.token,ad:this.name},e=>{e.jeton?this.token=e.jeton:e.ad_gerek?(this.token=null,this.handlers.needName(this.name?e.hata:null)):e.bitti&&this.close(e.hata)})}}send(e,t={}){return new Promise(n=>{if(!this.socket.connected)return n({hata:"Ba\u011Flant\u0131 koptu, yeniden ba\u011Flan\u0131yor."});this.socket.emit("hamle",{...t,t:e},s=>{s.yeniden&&this.join(),n(s)})})}async leave(){this.over=!0,await Promise.race([this.send("ayril"),new Promise(e=>setTimeout(e,1500))]),this.token=null}};var gr={pisti:{madePisti:[{text:"Baaam! Pi\u015Fti!",voices:{Elif:"elif-212a916839a0.m4a"}},{text:"Al sana pi\u015Fti! \xC7ay\u0131n\u0131 da tazele, moralin d\xFCzelsin.",voices:{Kemal:"kemal-24b1b539dfc7.m4a"}},{text:"Yaz ustam, on puan! Kalemin m\xFCrekkebi bitecek bu gidi\u015Fle.",voices:{Murat:"murat-22c0e270ec5f.m4a"}},{text:"Masa k\u0131r\u0131lacak masa! Bo\u015Funa m\u0131 otuz senedir oturuyoruz bu sandalyede?",voices:{Elif:"elif-a348f5fa4b6e.m4a"}},{text:"Bekliyordum bunu, iki eldir g\xF6z\xFCm o karttayd\u0131.",voices:{Kemal:"kemal-e8151c12b259.m4a"}},{text:"Pi\u015Fti dedi\u011Fin b\xF6yle vurulur, izle de \xF6\u011Fren!",voices:{Murat:"murat-72cb8fb2d96b.m4a"}},{text:"Aha! Tam on ikiden vurdum, pi\u015Fti!",by:"Kemal",voices:{Kemal:"kemal-5d00d449e7ae.m4a"}},{text:"Ver oradan on puan\u0131, hesab\u0131 sonra g\xF6r\xFCr\xFCz!",by:"Kemal",voices:{Kemal:"kemal-d0ff928ab1b2.m4a"}},{text:"Sen atmaya devam et, ben vurmaya devam edeyim!",by:"Kemal",voices:{Kemal:"kemal-04fb241c2cc8.m4a"}},{text:"Pi\u015Fti! Kusura bakma can\u0131m, oyun bu.",by:"Elif",voices:{Elif:"elif-d994137a21ca.m4a"}},{text:"Yava\u015F yava\u015F geldim, pat diye vurdum!",by:"Murat",voices:{Murat:"murat-8254aeba64d5.m4a"}},{text:"Al ulan, al da g\xFCn\xFCn\xFC g\xF6r!",by:"Kemal",argo:!0,voices:{Kemal:"kemal-a304999e63eb.m4a"}},{text:"Oh olsun, \xE7atla \u015Fimdi!",by:"Elif",argo:!0,voices:{Elif:"elif-5c174796b60c.m4a"}},{text:"Nah al\u0131rs\u0131n o kart\u0131, pi\u015Fti!",by:"Murat",argo:!0,voices:{Murat:"murat-f8d555ccac54.m4a"}},{text:"Al ulan pi\u015Ftiyi, sok cebine!",by:"Kemal",argo:!0,voices:{Kemal:"kemal-5535f0a24320.m4a"}},{text:"Nas\u0131l koydum ama, sesi sokaktan duyuldu!",by:"Elif",argo:!0,voices:{Elif:"elif-c57aa59aac94.m4a"}},{text:"Pi\u015Fti ulan e\u015F\u015Fo\u011Flue\u015Fekler, pi\u015Fti!",by:"Murat",kufur:!0,voices:{Murat:"murat-b2a3148d094e.m4a"}},{text:"A\u011Fz\u0131na s\u0131\xE7t\u0131m bu elin, pi\u015Fti!",by:"Kemal",kufur:!0,voices:{Kemal:"kemal-997c12acfcd0.m4a"}}],madeJackPisti:[{text:"Vale vale \xFCst\xFCne! Yirmi puan, yaz oraya kocaman!",voices:{Kemal:"kemal-4f39b8a6bc9b.m4a"}},{text:"B\xF6ylesi bayramdan bayrama olur, bug\xFCn bayram demek ki!",voices:{Murat:"murat-7a376a65c944.m4a"}},{text:"Valeyi valeyle vurdum, gerisini kahve halk\u0131 anlats\u0131n!",voices:{Elif:"elif-3f3f176f2214.m4a"}},{text:"Vale dedi\u011Fin b\xF6yle g\xFCnler i\xE7in saklan\u0131r!",by:"Kemal",voices:{Kemal:"kemal-e13313c40078.m4a"}}],gotPisti:[{text:"T\xFCh be!",voices:{Murat:"murat-f22d94d322da.m4a"}},{text:"Hay aksi! Elim k\u0131r\u0131lsayd\u0131 da atmasayd\u0131m.",voices:{Elif:"elif-7d34660da75e.m4a"}},{text:"Of, nas\u0131l att\u0131m onu ya? G\xF6z g\xF6re g\xF6re verdim adama on puan\u0131.",voices:{Kemal:"kemal-14c5e67e55e2.m4a"}},{text:"Yakt\u0131n beni! Oca\u011F\u0131ma incir a\u011Fac\u0131 diktin.",voices:{Murat:"murat-8addacc04cc3.m4a"}},{text:"Olmaz b\xF6yle \u015Fey, bu desteyi kim kard\u0131?",voices:{Elif:"elif-6f1ff7ab6f15.m4a"}},{text:"T\xFCh, elimle verdim! Bizim han\u0131m duymas\u0131n.",voices:{Kemal:"kemal-bec285408548.m4a"}},{text:"Yahu bu k\xE2\u011F\u0131d\u0131 nereden buldun, yeninde mi sakl\u0131yordun?",by:"Kemal",voices:{Kemal:"kemal-60013b175263.m4a"}},{text:"Eyvah eyvah, tansiyonum \xE7\u0131kt\u0131!",by:"Kemal",voices:{Kemal:"kemal-b099240644de.m4a"}},{text:"Bir daha sana k\xE2\u011F\u0131t atarsam iki olsun!",by:"Kemal",voices:{Kemal:"kemal-9fb448cd54d3.m4a"}},{text:"Aa, yok art\u0131k! Bunu da m\u0131 g\xF6rd\xFCm?",by:"Elif",voices:{Elif:"elif-151b8ded9066.m4a"}},{text:"Vay arkada\u015F, k\u0131rk y\u0131ll\u0131k eme\u011Fim gitti.",by:"Murat",voices:{Murat:"murat-8989626c243a.m4a"}},{text:"Hay ben b\xF6yle k\xE2\u011F\u0131d\u0131n... t\xF6vbe t\xF6vbe!",by:"Kemal",argo:!0,voices:{Kemal:"kemal-686f70bd4f17.m4a"}},{text:"Ulan yine mi sen, ulan yine mi pi\u015Fti!",by:"Kemal",argo:!0,voices:{Kemal:"kemal-12c0ef399483.m4a"}},{text:"Ay a\u011Fz\u0131m\u0131 bozdurma \u015Fimdi bana!",by:"Elif",argo:!0,voices:{Elif:"elif-b25ab97da841.m4a"}},{text:"Ulan bu ya\u015Fta k\xFCfrettirecek bana bu k\xE2\u011F\u0131t.",by:"Murat",argo:!0,voices:{Murat:"murat-fa98331d7248.m4a"}},{text:"Ben bunu sana \xF6detirim, yaz bir kenara.",by:"Elif",voices:{Elif:"elif-90df73dbe033.m4a"}},{text:"Hassiktir ya, yine mi pi\u015Fti!",by:"Kemal",kufur:!0,voices:{Kemal:"kemal-2aca2be16ce5.m4a"}},{text:"Siktir git, b\xF6yle k\xE2\u011F\u0131t m\u0131 olur!",by:"Kemal",kufur:!0,voices:{Kemal:"kemal-d3f61a27b3e8.m4a"}},{text:"A\u011Fz\u0131ma s\u0131\xE7t\u0131 resmen, pes!",by:"Elif",kufur:!0,voices:{Elif:"elif-e28a980d7d70.m4a"}},{text:"B\xF6yle k\xE2\u011F\u0131d\u0131n a\u011Fz\u0131na s\u0131\xE7ay\u0131m.",by:"Murat",kufur:!0,voices:{Murat:"murat-d9bc8a0d031c.m4a"}}],watchedPisti:[{text:"Vay be, ne vurdu! \xC7aylar devrilecek yahu.",voices:{Elif:"elif-ee53e1cfe9c1.m4a"}},{text:"Eline sa\u011Fl\u0131k, masa yerinden oynad\u0131.",voices:{Kemal:"kemal-382318d942db.m4a"}},{text:"Eyvah, bu el gitti bizden.",voices:{Murat:"murat-39a5c6bfe39d.m4a"}}],tookBigPile:[{text:"Toplad\u0131m hepsini, bereketli oldu!",voices:{Kemal:"kemal-5f2cf6617713.m4a"}},{text:"Sabreden dervi\u015F murad\u0131na ermi\u015F, gel bakal\u0131m buraya.",voices:{Murat:"murat-ed41f00bef54.m4a"}},{text:"Bunlar\u0131n hepsi bana laz\u0131md\u0131, kusura bakmay\u0131n.",voices:{Elif:"elif-72740cf023d3.m4a"}},{text:"Gelin yavrular\u0131m, gelin baban\u0131za!",by:"Kemal",voices:{Kemal:"kemal-efbefbdb7ddc.m4a"}},{text:"Koca desteyi tek kartla g\xF6t\xFCrd\xFCm, g\xF6rd\xFCn m\xFC?",by:"Kemal",voices:{Kemal:"kemal-46d451198463.m4a"}},{text:"Hepsi benim, te\u015Fekk\xFCr ederim!",by:"Elif",voices:{Elif:"elif-de42f850ce35.m4a"}},{text:"Sab\u0131rla koruk helva olurmu\u015F, bak oldu.",by:"Murat",voices:{Murat:"murat-64001f2d8d10.m4a"}}],lostBigPile:[{text:"Hepsini g\xF6t\xFCrd\xFC ya, bize bir as bile b\u0131rakmad\u0131!",voices:{Murat:"murat-c73e61fc7291.m4a"}},{text:"T\xFCh, bir tur daha gelseydi benimdi onlar.",voices:{Elif:"elif-bbf303f86e74.m4a"}},{text:"Yava\u015F ye, bo\u011Faz\u0131nda kalacak!",voices:{Kemal:"kemal-1f30213ff921.m4a"}},{text:"Al al, doymad\u0131n bir t\xFCrl\xFC!",by:"Kemal",voices:{Kemal:"kemal-8ab2a9b0a99d.m4a"}},{text:"O y\u0131\u011F\u0131na iki eldir g\xF6z koymu\u015Ftum ben.",by:"Kemal",voices:{Kemal:"kemal-db8f380a23c1.m4a"}},{text:"Ay i\xE7im gitti, ne g\xFCzel birikmi\u015Fti.",by:"Elif",voices:{Elif:"elif-5c04526eff6b.m4a"}},{text:"Koca y\u0131\u011F\u0131n gitti, i\xE7ime oturdu.",by:"Murat",voices:{Murat:"murat-32647ee10f13.m4a"}},{text:"Ulan hepsini s\xFCp\xFCrd\xFCn be, doymaz m\u0131s\u0131n sen?",by:"Kemal",argo:!0,voices:{Kemal:"kemal-e33368a09e4b.m4a"}},{text:"Lan bir tane de bana b\u0131raksayd\u0131n, insafs\u0131z.",by:"Murat",argo:!0,voices:{Murat:"murat-eda8fb39c8b0.m4a"}},{text:"Yuh, bir boku da bize b\u0131rak!",by:"Kemal",kufur:!0,voices:{Kemal:"kemal-cfdf03be4eaf.m4a"}},{text:"G\xF6t\xFCrd\xFC it o\u011Flu it, hepsini g\xF6t\xFCrd\xFC.",by:"Murat",kufur:!0,voices:{Murat:"murat-396597259195.m4a"}}],handStart:[{text:"Hadi hay\u0131rl\u0131s\u0131, k\xE2\u011F\u0131d\u0131n iyisi bana gelsin.",voices:{Elif:"elif-a1c0f4b24608.m4a"}},{text:"\u0130yi kar, iyi! Ge\xE7en el b\xFCt\xFCn valeler ayn\u0131 ki\u015Fiye gitti.",voices:{Kemal:"kemal-e8669d332afe.m4a"}},{text:"Kaybeden \xE7aylar\u0131 \u0131smarlar, ba\u015Ftan s\xF6yleyeyim.",voices:{Murat:"murat-8e9e15ec8ae7.m4a"}},{text:"Da\u011F\u0131t bakal\u0131m, bu el r\xFCzg\xE2r benden esiyor.",by:"Kemal",voices:{Kemal:"kemal-7fdfcabc0f72.m4a"}},{text:"\u015Eu k\xE2\u011F\u0131tlar\u0131 iyi kar, ge\xE7en sefer hepsi sana gitti.",by:"Kemal",voices:{Kemal:"kemal-ad9175b34f4b.m4a"}},{text:"Bu el benim, \u015Fimdiden s\xF6yleyeyim.",by:"Elif",voices:{Elif:"elif-187e910764f1.m4a"}},{text:"Rastgele arkada\u015Flar, k\xE2\u011F\u0131t hepimize g\xFCls\xFCn.",by:"Murat",voices:{Murat:"murat-4c4588c79ca4.m4a"}}],waiting:[{text:"Hadi ustam, \xE7ay so\u011Fudu, biz de so\u011Fuduk.",voices:{Kemal:"kemal-6bc7010fb77e.m4a"}},{text:"At birini gitsin, merkez bankas\u0131 m\u0131 y\xF6netiyorsun?",voices:{Murat:"murat-2f4ecb90ae9f.m4a"}},{text:"S\u0131ra sende ha! Ak\u015Fam ezan\u0131na kadar beklemeyelim.",voices:{Elif:"elif-e88184156482.m4a"}},{text:"Karde\u015Fim, k\xE2\u011F\u0131t se\xE7iyorsun, k\u0131z istemiyorsun!",by:"Kemal",voices:{Kemal:"kemal-7e33e6077179.m4a"}},{text:"Sen d\xFC\u015F\xFCn\xFCrken ben iki \xE7ay i\xE7tim.",by:"Kemal",voices:{Kemal:"kemal-a03bf3f20a4c.m4a"}},{text:"Uyudun mu? S\u0131ra sende, s\u0131ra sende!",by:"Elif",voices:{Elif:"elif-4dde2af70b29.m4a"}},{text:"Acele etme evlad\u0131m, ama sabah da oldu hani.",by:"Murat",voices:{Murat:"murat-0471f136f677.m4a"}},{text:"At ulan art\u0131k \u015Fu k\xE2\u011F\u0131d\u0131, k\xF6k sald\u0131k burada!",by:"Kemal",argo:!0,voices:{Kemal:"kemal-bdc629bdf543.m4a"}},{text:"At da gidelim evlad\u0131m, s\xF6vd\xFCrme adam\u0131.",by:"Murat",argo:!0,voices:{Murat:"murat-f651806c9fda.m4a"}},{text:"K\xE2\u011F\u0131tlarla bak\u0131\u015Fma, at birini.",by:"Elif",voices:{Elif:"elif-1aad8969ade8.m4a"}},{text:"At lan art\u0131k, g\xF6t\xFCm\xFCz uyu\u015Ftu!",by:"Kemal",kufur:!0,voices:{Kemal:"kemal-1b9b701530f7.m4a"}}],wonHand:[{text:"Bu el benim, afiyet olsun.",voices:{Murat:"murat-cc560bbc1934.m4a"}},{text:"Yava\u015F yava\u015F gidiyoruz, acele i\u015Fe \u015Feytan kar\u0131\u015F\u0131r.",voices:{Elif:"elif-b021181f888e.m4a"}},{text:"G\xF6rd\xFCn\xFCz m\xFC, tecr\xFCbe konu\u015Fuyor.",voices:{Kemal:"kemal-3a8eb1dc69e6.m4a"}},{text:"Yaz yazboza, kalem dayanmaz bana!",by:"Kemal",voices:{Kemal:"kemal-8100734d65fc.m4a"}},{text:"Daha yeni \u0131s\u0131nd\u0131m, as\u0131l \u015Fimdi ba\u015Fl\u0131yoruz.",by:"Kemal",voices:{Kemal:"kemal-22ce28c46cac.m4a"}},{text:"Nas\u0131l oynad\u0131m ama, alk\u0131\u015F yok mu?",by:"Elif",voices:{Elif:"elif-3f963f6a0385.m4a"}},{text:"Eski toprak derler buna.",by:"Murat",voices:{Murat:"murat-88770987cced.m4a"}},{text:"Tecr\xFCbe parayla sat\u0131lm\u0131yor evlad\u0131m.",by:"Murat",voices:{Murat:"murat-3817a83b1ad5.m4a"}},{text:"Kapak olsun hepinize!",by:"Kemal",argo:!0,voices:{Kemal:"kemal-f7dda67c7b05.m4a"}}],lostHand:[{text:"K\xE2\u011F\u0131t gelmedi ki, gelmeyince ne yaps\u0131n adam?",voices:{Elif:"elif-a07d378ace16.m4a"}},{text:"Bir sonraki ele bakar\u0131z, daha g\xFCn ak\u015Fam olmad\u0131.",voices:{Kemal:"kemal-a565723dc848.m4a"}},{text:"\u015Eans bug\xFCn izinli galiba.",voices:{Murat:"murat-ae3a79546345.m4a"}},{text:"Bu el hediyem olsun, sonrakinde g\xF6r\xFC\u015F\xFCr\xFCz.",by:"Kemal",voices:{Kemal:"kemal-cda2993fdae4.m4a"}},{text:"Bana hep bo\u015F k\xE2\u011F\u0131t geldi, vallahi bak.",by:"Kemal",voices:{Kemal:"kemal-7bb8f363f7e5.m4a"}},{text:"Moralim bozuldu, bana bir \xE7ay s\xF6yleyin.",by:"Elif",voices:{Elif:"elif-7c6135d98842.m4a"}},{text:"Ya\u015Fland\u0131k be, eskiden b\xF6yle miydi?",by:"Murat",voices:{Murat:"murat-dd536672da5d.m4a"}},{text:"Bok gibi k\xE2\u011F\u0131t geldi, bok gibi!",by:"Kemal",kufur:!0,voices:{Kemal:"kemal-b0bc71410539.m4a"}}],wonGame:[{text:"Oyun bitti, \xE7aylar sizden! Yan\u0131na da birer simit al\u0131r\u0131z.",voices:{Kemal:"kemal-a4f3ba9c0b29.m4a"}},{text:"Usta buradaym\u0131\u015F, hesab\u0131 da kaybedenler \xF6desin!",voices:{Murat:"murat-89e2868d2611.m4a"}},{text:"Bug\xFCn bana kimse dayanamaz, var m\u0131 bir el daha?",voices:{Elif:"elif-62805433f96f.m4a"}},{text:"Kalk kalk, sandalyeyi \u015Fampiyona b\u0131rak!",by:"Kemal",voices:{Kemal:"kemal-3a4ec8c57cb5.m4a"}},{text:"Yendim ulan hepinizi, \xE7ay s\xF6yleyin bana!",by:"Kemal",argo:!0,voices:{Kemal:"kemal-8dcea6d7310b.m4a"}},{text:"Hepinizin can\u0131na okudum ulan!",by:"Kemal",argo:!0,voices:{Kemal:"kemal-a82da52b2a7a.m4a"}}],lostGame:[{text:"Helal olsun, g\xFCzel oynad\u0131n, hakk\u0131n\u0131 verelim.",voices:{Murat:"murat-97543c66e692.m4a"}},{text:"R\xF6van\u015F isterim! B\xF6yle kalk\u0131lmaz bu masadan.",voices:{Elif:"elif-c584204ac19a.m4a"}},{text:"Tamam tamam, \xE7aylar benden. Ama yar\u0131n g\xF6r\xFC\u015F\xFCr\xFCz.",voices:{Kemal:"kemal-b39dd7ce6931.m4a"}},{text:"Helal sana, bug\xFCn k\xE2\u011F\u0131t seni sevdi.",by:"Kemal",voices:{Kemal:"kemal-43a3eb32c2e7.m4a"}},{text:"Masay\u0131 kapatmay\u0131n, h\u0131rs yapt\u0131m ben!",by:"Kemal",voices:{Kemal:"kemal-d797cbb268a6.m4a"}},{text:"B\xF6yle oyunun ben taa... neyse, \xE7ocuk var.",by:"Kemal",argo:!0,voices:{Kemal:"kemal-19e12c5bc8c4.m4a"}},{text:"S\u0131\xE7t\u0131k, \xE7aylar yine bana kald\u0131!",by:"Kemal",kufur:!0,voices:{Kemal:"kemal-57b55ba79d99.m4a"}}],smallTake:[{text:"Bunu da alal\u0131m, dursun kenarda.",by:"Kemal",voices:{Kemal:"kemal-4d5b245b0c18.m4a"}},{text:"Damlaya damlaya g\xF6l olur.",by:"Kemal",voices:{Kemal:"kemal-6525f9dedf58.m4a"}},{text:"Ufak ufak topluyoruz.",by:"Elif",voices:{Elif:"elif-be76fd21eb5c.m4a"}},{text:"Az olsun, benim olsun.",by:"Murat",voices:{Murat:"murat-fe631acfd7cf.m4a"}},{text:"Cebe \xFC\xE7 be\u015F, fena de\u011Fil.",by:"Kemal",voices:{Kemal:"kemal-c125df32e44f.m4a"}}],jackTake:[{text:"Vale geldi, meydan temizlendi!",by:"Kemal",voices:{Kemal:"kemal-9bc9d8065ab7.m4a"}},{text:"Valeyi bozdurdum ama de\u011Fdi.",by:"Kemal",voices:{Kemal:"kemal-2df25614af96.m4a"}},{text:"Valem vard\u0131, s\xFCrpriz!",by:"Elif",voices:{Elif:"elif-a3b546cfd21d.m4a"}},{text:"\u015Eu valeyi iki turdur \u0131s\u0131t\u0131yordum.",by:"Murat",voices:{Murat:"murat-73029351bdcb.m4a"}},{text:"Vale dedi\u011Fin s\xFCp\xFCrge gibi olacak.",by:"Kemal",voices:{Kemal:"kemal-10900c2bff42.m4a"}}],openThrow:[{text:"At\u0131yorum ama elim titriyor, sak\u0131n vurma.",by:"Kemal",voices:{Kemal:"kemal-eaebcfb3d979.m4a"}},{text:"Al sana sahipsiz k\xE2\u011F\u0131t, insaf et.",by:"Kemal",voices:{Kemal:"kemal-ab1122185f07.m4a"}},{text:"\u015Eimdi bunu atsam vurursun sen.",by:"Elif",voices:{Elif:"elif-d4e3df45c21d.m4a"}},{text:"Bo\u015F yere atmak, aslan\u0131n a\u011Fz\u0131na el sokmak.",by:"Murat",voices:{Murat:"murat-a517990fb9a1.m4a"}},{text:"Buna vurursan k\xFCserim ulan!",by:"Kemal",argo:!0,voices:{Kemal:"kemal-6a325c762c7b.m4a"}}],ahead:[{text:"Fark a\xE7\u0131l\u0131yor, haberin olsun.",by:"Kemal",voices:{Kemal:"kemal-353c9fea97d9.m4a"}},{text:"Arkada kalanlara selam olsun!",by:"Elif",voices:{Elif:"elif-bcb12e86a3b6.m4a"}},{text:"\xD6ndeyim ama belli etmiyorum.",by:"Murat",voices:{Murat:"murat-7cd836ce5552.m4a"}}],behind:[{text:"Arkadan geliyorum, ayak sesimi duyuyor musun?",by:"Kemal",voices:{Kemal:"kemal-9c1e3f94e1da.m4a"}},{text:"Bu oyun daha d\xF6nmedi, bekleyin.",by:"Elif",voices:{Elif:"elif-cce584813830.m4a"}},{text:"Yava\u015F giden yol al\u0131r, g\xF6receksiniz.",by:"Murat",voices:{Murat:"murat-adef87ec9a96.m4a"}}]},okey:{handStart:[{text:"Hadi hay\u0131rl\u0131s\u0131, ta\u015Flar g\xFCzel gelsin.",voices:{Elif:"elif-4e1bb899a8df.m4a"}},{text:"Bir \xE7ay daha s\xF6yleyin, bu el uzun s\xFCrecek.",voices:{Kemal:"kemal-f5dc11705256.m4a"}},{text:"Okey bana gelsin de gerisi m\xFChim de\u011Fil.",voices:{Murat:"murat-c28150337a0b.m4a"}}],thinking:[{text:"Hmm... Dur bakay\u0131m...",voices:{Kemal:"kemal-032ca70b2d43.m4a"}},{text:"Ne atsam, ne atsam? Atsam olmuyor, tutsam olmuyor.",voices:{Murat:"murat-c8151ab580f5.m4a"}},{text:"Bir ta\u015F, bir ta\u015F gelse a\xE7aca\u011F\u0131m, inan ki.",voices:{Elif:"elif-9c96b463332e.m4a"}},{text:"Acele yok, ta\u015F ka\xE7m\u0131yor ya.",voices:{Kemal:"kemal-951aa7c11604.m4a"}},{text:"Bu ta\u015F\u0131 atarsam arkamdan konu\u015Fursunuz siz.",voices:{Murat:"murat-829e43a89084.m4a"}},{text:"Allah'\u0131m bir okey, ba\u015Fka bir \u015Fey istemem.",voices:{Elif:"elif-2e4be90839ac.m4a"}},{text:"Bunu atsam biri al\u0131r, atmasam ben yanar\u0131m.",by:"Kemal",voices:{Kemal:"kemal-3ccc82d1d096.m4a"}},{text:"Ne boktan ta\u015Flar bunlar, hi\xE7biri birbirini tan\u0131m\u0131yor.",by:"Kemal",kufur:!0,voices:{Kemal:"kemal-172787d5e73c.m4a"}}],opened:[{text:"A\xE7t\u0131m, buyurun! Ta\u015F\u0131n\u0131z varsa i\u015Fleyin.",voices:{Murat:"murat-4ed1e1729ca0.m4a"}},{text:"Oh be, a\xE7t\u0131k sonunda, i\xE7ime oturmu\u015Ftu.",voices:{Elif:"elif-33148d7a3b60.m4a"}},{text:"Serdim \xF6n\xFCme, bak\u0131n bak\u0131n, g\xF6z\xFCn\xFCz g\xF6nl\xFCn\xFCz a\xE7\u0131ls\u0131n.",voices:{Kemal:"kemal-009d2494832e.m4a"}},{text:"\xC7ekilin yoldan, a\xE7t\u0131m geliyorum!",by:"Kemal",voices:{Kemal:"kemal-c4ca45fc4560.m4a"}},{text:"A\xE7 kap\u0131y\u0131 bezirg\xE2n ba\u015F\u0131, a\xE7t\u0131m!",by:"Elif",voices:{Elif:"elif-8f0d8210f99d.m4a"}}],openedPairs:[{text:"\xC7iftten a\xE7t\u0131m! Herkes seri pe\u015Finde, ben \xE7ift.",voices:{Elif:"elif-8067f4603515.m4a"}},{text:"\xC7ifte gittim, cesaret ister bu i\u015Fler.",voices:{Kemal:"kemal-a97188bd1a24.m4a"}},{text:"Be\u015F \xE7ift, on ta\u015F, buyurun say\u0131n!",voices:{Murat:"murat-ed94f3fa996c.m4a"}}],othersOpened:[{text:"Eyvah, elimde koca koca ta\u015Flar kald\u0131.",voices:{Kemal:"kemal-0a162b2302e4.m4a"}},{text:"Vay anas\u0131n\u0131, ne ara toplad\u0131n onu sen?",voices:{Murat:"murat-d94fced7dc2a.m4a"}},{text:"A\xE7t\u0131 yine bu, ta\u015Flar\u0131 okuyor mu ne?",voices:{Elif:"elif-87286663ab66.m4a"}},{text:"Ulan ne ara a\xE7t\u0131n, hile mi var bunda?",by:"Kemal",argo:!0,voices:{Kemal:"kemal-1ea669edb635.m4a"}},{text:"Siktir, ne ara toplad\u0131n onca ta\u015F\u0131!",by:"Kemal",kufur:!0,voices:{Kemal:"kemal-512479006fb2.m4a"}}],youOpened:[{text:"Ooo, usta a\xE7t\u0131! Eline sa\u011Fl\u0131k.",voices:{Murat:"murat-605e29aeb9dc.m4a"}},{text:"Nihayet a\xE7t\u0131n, biz de uyuyakald\u0131n sand\u0131k.",voices:{Elif:"elif-97422a995cff.m4a"}},{text:"Helal olsun, g\xFCzel ta\u015Flar gelmi\u015F sana.",voices:{Kemal:"kemal-58884e688a8c.m4a"}}],tookDiscard:[{text:"Tam arad\u0131\u011F\u0131m ta\u015F! Eyvallah kom\u015Fu, \xE7ay\u0131n benden.",voices:{Elif:"elif-28ec5186a100.m4a"}},{text:"Bunu bana att\u0131n ya, sana bir \xF6m\xFCr dua ederim.",voices:{Kemal:"kemal-badbd00a3e61.m4a"}},{text:"Sa\u011F olas\u0131n, iki saattir bunu bekliyordum.",voices:{Murat:"murat-f76b522180e4.m4a"}},{text:"Ulan g\xF6kte ararken yerde buldum!",by:"Kemal",argo:!0,voices:{Kemal:"kemal-4c29fc62bf48.m4a"}}],myDiscardTaken:[{text:"T\xFCh, vermeseydim ke\u015Fke!",voices:{Kemal:"kemal-1c3a67304de4.m4a"}},{text:"Vay, onu mu bekliyordun? Bilsem yutard\u0131m o ta\u015F\u0131.",voices:{Murat:"murat-6d6c3a19d91f.m4a"}},{text:"Hay ben bu elin... G\xF6z g\xF6re g\xF6re verdim.",voices:{Elif:"elif-23372a7974ad.m4a"}},{text:"Hassiktir, elimle verdim ta\u015F\u0131!",by:"Kemal",kufur:!0,voices:{Kemal:"kemal-104a3c9cd255.m4a"}}],foul:[{text:"T\xFCh, i\u015Flekmi\u015F! G\xF6zl\xFCk takma zaman\u0131 gelmi\u015F.",voices:{Murat:"murat-fc2d424da7ca.m4a"}},{text:"Mecburen att\u0131m, elimde ba\u015Fka ta\u015F m\u0131 vard\u0131?",voices:{Elif:"elif-37b9eeb4f302.m4a"}},{text:"Yaz y\xFCz biri yaz, zaten batm\u0131\u015F\u0131z.",voices:{Kemal:"kemal-cd8c51930000.m4a"}},{text:"Hay ben b\xF6yle ta\u015F\u0131n... t\xF6vbe esta\u011Ffurullah!",by:"Kemal",argo:!0,voices:{Kemal:"kemal-5db8eadaf579.m4a"}},{text:"Ulan g\xF6z\xFCm de k\xF6r olmu\u015F, i\u015Flek att\u0131m.",by:"Murat",argo:!0,voices:{Murat:"murat-5a6240893e75.m4a"}},{text:"Hassiktir, i\u015Flekmi\u015F lan!",by:"Kemal",kufur:!0,voices:{Kemal:"kemal-585d264b0ecb.m4a"}},{text:"S\u0131\xE7t\u0131m bat\u0131rd\u0131m, yaz y\xFCz biri.",by:"Murat",kufur:!0,voices:{Murat:"murat-35763475765e.m4a"}}],youFouled:[{text:"\u0130\u015Flek att\u0131n ustam, yaz oraya y\xFCz biri!",voices:{Elif:"elif-96da61c0e053.m4a"}},{text:"Hop hop, masaya bak masaya! Cezay\u0131 yedin.",voices:{Kemal:"kemal-c26baa241c97.m4a"}},{text:"Bu ikram\u0131n\u0131 unutmam, sa\u011F olas\u0131n.",voices:{Murat:"murat-bf182bd4dcf7.m4a"}},{text:"\u0130\u015Flek att\u0131n lan, yaz y\xFCz biri, yaz!",by:"Kemal",argo:!0,voices:{Kemal:"kemal-8ddf0674410c.m4a"}},{text:"K\xF6r m\xFCs\xFCn can\u0131m, koca per orada duruyor!",by:"Elif",argo:!0,voices:{Elif:"elif-02d30847e8ed.m4a"}},{text:"G\xF6zl\xFC\u011F\xFCn\xFC tak evlad\u0131m, i\u015Flekti o.",by:"Murat",voices:{Murat:"murat-3c574d4c75bd.m4a"}},{text:"Bok yedin, yaz y\xFCz biri!",by:"Kemal",kufur:!0,voices:{Kemal:"kemal-18bc1ee01afc.m4a"}}],youReturned:[{text:"Ald\u0131n, geri koydun. Bakkal m\u0131 buras\u0131? Y\xFCz bir!",voices:{Kemal:"kemal-bb22921bd152.m4a"}},{text:"Olmaz \xF6yle deneme yan\u0131lma, ceza var ceza.",voices:{Murat:"murat-8fe43b837845.m4a"}},{text:"Ta\u015F dedi\u011Fin al\u0131n\u0131nca kullan\u0131l\u0131r ustam, yaz y\xFCz biri.",voices:{Elif:"elif-531cd2b187d7.m4a"}}],won:[{text:"Bitti! Ge\xE7mi\u015F olsun arkada\u015Flar.",voices:{Murat:"murat-c6d60f7e65dd.m4a"}},{text:"Hadi yaz\u0131n bakal\u0131m, elinizde ne kald\u0131ysa say\u0131n.",voices:{Elif:"elif-f4b9d8750579.m4a"}},{text:"El benim, \xE7aylar sizden! Benimki a\xE7\u0131k olsun.",voices:{Kemal:"kemal-70ed4d9a21bf.m4a"}},{text:"Bitti ulan! Kalk\u0131n, herkes evine!",by:"Kemal",argo:!0,voices:{Kemal:"kemal-a6e1a9a0644e.m4a"}},{text:"Bitti lan, hepinizi fena benzettim!",by:"Kemal",argo:!0,voices:{Kemal:"kemal-61b1ff723bda.m4a"}}],wonBig:[{text:"Vurdum mu b\xF6yle vururum! Yazboza s\u0131\u011Fmaz bu ceza!",voices:{Elif:"elif-05c416343ba3.m4a"}},{text:"B\xF6yle biti\u015Fi kahvenin duvar\u0131na asarlar!",voices:{Kemal:"kemal-dcde08b43e7f.m4a"}},{text:"Size ac\u0131yorum ama kural kural, yaz\u0131n \xE7ift \xE7ift!",voices:{Murat:"murat-9f3b091ca600.m4a"}}],lost:[{text:"T\xFCh, bir ta\u015F kalm\u0131\u015Ft\u0131, bir ta\u015F!",voices:{Kemal:"kemal-5d4dcc651e0a.m4a"}},{text:"Hay aksi, elimde patlad\u0131 koca koca ta\u015Flar.",voices:{Murat:"murat-94f90a62b170.m4a"}},{text:"Of of, a\xE7amadan bitti ya, bu nas\u0131l kader?",voices:{Elif:"elif-94f9fe5f063c.m4a"}},{text:"Bu el say\u0131lmaz desem, sayars\u0131n\u0131z siz.",voices:{Kemal:"kemal-506b62d3af4d.m4a"}},{text:"Ta\u015Flar bana k\xFCs, ba\u015Fka a\xE7\u0131klamas\u0131 yok.",voices:{Murat:"murat-5384b34e82d3.m4a"}},{text:"Olsun, son g\xFClen iyi g\xFCler.",voices:{Elif:"elif-bd8cb9638fcd.m4a"}},{text:"Ulan bir ta\u015F, bir ta\u015F kalm\u0131\u015Ft\u0131 be!",by:"Kemal",argo:!0,voices:{Kemal:"kemal-4b9774b4dbfb.m4a"}},{text:"K\xFCfrettirecek bu ta\u015Flar beni sonunda.",by:"Elif",argo:!0,voices:{Elif:"elif-b37e50100deb.m4a"}},{text:"B\xF6yle talihin i\xE7ine t\xFCk\xFCreyim.",by:"Murat",argo:!0,voices:{Murat:"murat-7257460a409c.m4a"}},{text:"B\xF6yle \u015Fans\u0131n a\u011Fz\u0131na s\u0131\xE7ay\u0131m!",by:"Kemal",kufur:!0,voices:{Kemal:"kemal-b062ada2076a.m4a"}},{text:"Boktan bir eldi, ge\xE7elim.",by:"Elif",kufur:!0,voices:{Elif:"elif-92be728be18b.m4a"}}],ranOut:[{text:"Ta\u015F da bitti, iyi mi? Say\u0131n bakal\u0131m elinizi.",voices:{Murat:"murat-d9ffab44abf4.m4a"}},{text:"Ortada ta\u015F kalmad\u0131, herkes hesab\u0131n\u0131 versin.",voices:{Elif:"elif-4767f547f109.m4a"}},{text:"Kimse bitemedi, hepimize ge\xE7mi\u015F olsun.",voices:{Kemal:"kemal-d637abccf279.m4a"}},{text:"Ta\u015F bitti, hep beraber s\u0131\xE7t\u0131k!",by:"Kemal",kufur:!0,voices:{Kemal:"kemal-5b8d06a1dbd2.m4a"}}],fewTiles:[{text:"Ta\u015F azald\u0131, elini a\xE7an a\xE7s\u0131n, sonra a\u011Flamak yok.",voices:{Elif:"elif-5ef20310ba47.m4a"}},{text:"A\xE7amad\u0131m gitti, bu el bana yaramad\u0131.",voices:{Kemal:"kemal-ece3f6edc7ea.m4a"}},{text:"Be\u015F ta\u015F kald\u0131 kalmad\u0131, kalbim dayanm\u0131yor.",voices:{Murat:"murat-78e5b4e8f9ea.m4a"}},{text:"Ta\u015F bitiyor lan, a\xE7s\u0131n biri elini!",by:"Kemal",argo:!0,voices:{Kemal:"kemal-e10646906858.m4a"}}],waiting:[{text:"Hadi ustam, \xE7ay so\u011Fudu, ikinciyi s\xF6yledik.",voices:{Kemal:"kemal-6a00069f3be5.m4a"}},{text:"S\u0131ra sende ha! Ta\u015Flar \xE7i\xE7ek a\xE7t\u0131 beklemekten.",voices:{Murat:"murat-58df317d017d.m4a"}},{text:"Bu kadar d\xFC\u015F\xFCnsem \xFCniversiteyi bitirirdim.",voices:{Elif:"elif-2809176d6c43.m4a"}},{text:"At ulan \u015Fu ta\u015F\u0131, a\u011Fa\xE7 olduk burada!",by:"Kemal",argo:!0,voices:{Kemal:"kemal-db64de52a037.m4a"}},{text:"At evlad\u0131m \u015Fu ta\u015F\u0131, g\xF6t\xFCm sandalyeye yap\u0131\u015Ft\u0131.",by:"Murat",kufur:!0,voices:{Murat:"murat-1bb0a6ea8278.m4a"}}]},muhabbet:{solo:[{text:"Bizim han\u0131m arad\u0131, be\u015F dakikaya geliyorum dedim. O d\xFCn ak\u015Famd\u0131.",by:"Kemal",voices:{Kemal:"kemal-85a359b0b179.m4a"}},{text:"Doktor \xE7ay\u0131 azalt dedi, ben de doktoru azaltt\u0131m.",by:"Kemal",voices:{Kemal:"kemal-3b52c2c8298a.m4a"}},{text:"Televizyonda ma\xE7 var, kimse izlemiyor, herkes hakem.",by:"Kemal",voices:{Kemal:"kemal-cc7c89d02eaa.m4a"}},{text:"Bu sandalyenin aya\u011F\u0131 h\xE2l\xE2 sallan\u0131yor, \xFC\xE7 senedir s\xF6yl\xFCyorum.",by:"Kemal",voices:{Kemal:"kemal-84603360ed07.m4a"}},{text:"D\u0131\u015Far\u0131s\u0131 buz gibi, buras\u0131 mis. Eve gidilir mi \u015Fimdi?",by:"Kemal",voices:{Kemal:"kemal-721973d5b9f5.m4a"}},{text:"\xC7ay m\u0131 i\xE7sem, oralet mi? Hayat\u0131n zor sorular\u0131.",by:"Kemal",voices:{Kemal:"kemal-b14ee4b7308d.m4a"}},{text:"Eskiden bu kahvede saz \xE7al\u0131n\u0131rd\u0131, \u015Fimdi telefon \xE7al\u0131yor.",by:"Murat",voices:{Murat:"murat-090cc397a85c.m4a"}},{text:"\xC7ayc\u0131 beni g\xF6r\xFCnce demli\u011Fi tazeliyor, sa\u011F olsun.",by:"Murat",voices:{Murat:"murat-9f810f1a8932.m4a"}},{text:"Bu kahvenin \xE7ay\u0131 ba\u015Fka, evde ayn\u0131s\u0131n\u0131 yapam\u0131yorum.",by:"Elif",voices:{Elif:"elif-b4f1a4ff51cd.m4a"}},{text:"B\u0131rak\u0131n \u015Fu telefonlar\u0131 da iki laf edelim.",by:"Elif",voices:{Elif:"elif-d10504c67e33.m4a"}},{text:"Ulan bu \xE7ay da \xE7ay de\u011Fil, bula\u015F\u0131k suyu.",by:"Kemal",argo:!0,voices:{Kemal:"kemal-cd703b14f68e.m4a"}},{text:"Kapat\u0131n lan \u015Fu televizyonu, kafam \u015Fi\u015Fti.",by:"Murat",argo:!0,voices:{Murat:"murat-0d76243517af.m4a"}},{text:"Bu ay elektrik faturas\u0131 geldi, lambadan \xF6z\xFCr diledim.",by:"Kemal",voices:{Kemal:"kemal-d2562fd55f75.m4a"}},{text:"Ben bu kahvenin demirba\u015F\u0131y\u0131m, sandalyeler benden sonra geldi.",by:"Kemal",voices:{Kemal:"kemal-7163d3662e56.m4a"}},{text:"Rejimdeyim, o y\xFCzden simidin yar\u0131s\u0131n\u0131 sonra yiyece\u011Fim.",by:"Kemal",voices:{Kemal:"kemal-077a7a38b829.m4a"}},{text:"Arabay\u0131 sanayiye b\u0131rakt\u0131m, usta arabay\u0131 benden \xE7ok sevdi.",by:"Kemal",voices:{Kemal:"kemal-8c2e294c6fc9.m4a"}},{text:"Kahveye gelmesem evde i\u015F \xE7\u0131k\u0131yor, mecburen geliyorum.",by:"Kemal",voices:{Kemal:"kemal-91361b89a1a7.m4a"}},{text:"\u015Eu cam\u0131 biri silsin, d\u0131\u015Far\u0131da mevsim de\u011Fi\u015Fmi\u015F haberimiz yok.",by:"Elif",voices:{Elif:"elif-66c9f0c26eef.m4a"}},{text:"Dedikodu sevmem, ama duyunca da unutmam.",by:"Elif",voices:{Elif:"elif-02b1a506e179.m4a"}},{text:"Torun telefona oyun y\xFCkledi, beni yeniyor kerata.",by:"Murat",voices:{Murat:"murat-5996c43cac2c.m4a"}},{text:"G\xF6zl\xFC\u011F\xFCm g\xF6z\xFCmdeymi\u015F, yar\u0131m saattir ar\u0131yorum.",by:"Murat",voices:{Murat:"murat-d90482349e8c.m4a"}},{text:"Ulan bu sandalyeye kim \xE7ivi koydu?",by:"Kemal",argo:!0,voices:{Kemal:"kemal-5d4526866b91.m4a"}},{text:"Ulan bu romatizma beni bitirecek.",by:"Murat",argo:!0,voices:{Murat:"murat-f37eb58b3935.m4a"}},{text:"Bu havan\u0131n da a\u011Fz\u0131na s\u0131\xE7ay\u0131m, \xFC\xE7 g\xFCnd\xFCr ya\u011F\u0131yor.",by:"Kemal",kufur:!0,voices:{Kemal:"kemal-d01f66730a85.m4a"}},{text:"Hassiktir, oca\u011F\u0131 a\xE7\u0131k unuttum galiba!",by:"Kemal",kufur:!0,voices:{Kemal:"kemal-5fd58cbb79fe.m4a"}},{text:"B\xF6yle maa\u015F\u0131n i\xE7ine edeyim, ay\u0131n be\u015Finde bitti.",by:"Kemal",kufur:!0,voices:{Kemal:"kemal-d976b8eb0f2d.m4a"}},{text:"Boktan bir g\xFCnd\xFC, buraya geldim de a\xE7\u0131ld\u0131m.",by:"Elif",kufur:!0,voices:{Elif:"elif-974ccc44346b.m4a"}},{text:"G\xF6t\xFCm dondu ulan, \u015Fu sobaya bir odun at\u0131n.",by:"Murat",kufur:!0,voices:{Murat:"murat-d8b3656c0017.m4a"}}],treated:[{text:"Eyvallah ustam, kesene bereket!",by:"Kemal",voices:{Kemal:"kemal-6d29159d8d69.m4a"}},{text:"\xC7ay \u0131smarlayan\u0131n eli bol olur, sa\u011F ol.",by:"Kemal",voices:{Kemal:"kemal-2eaf0b9d97b8.m4a"}},{text:"Ay \xE7ok incesin, te\u015Fekk\xFCr ederim!",by:"Elif",voices:{Elif:"elif-a5853c770049.m4a"}},{text:"\xD6mr\xFCne bereket evlad\u0131m, dilim dama\u011F\u0131m kurumu\u015Ftu.",by:"Murat",voices:{Murat:"murat-c68e9db06062.m4a"}}],orderedAlone:[{text:"Oo, tek ba\u015F\u0131na m\u0131? Bize yok mu?",by:"Kemal",voices:{Kemal:"kemal-a183bb4f73d3.m4a"}},{text:"Afiyet olsun, g\xF6z\xFCm kald\u0131 ama.",by:"Kemal",voices:{Kemal:"kemal-d52b814a02b2.m4a"}},{text:"Kokusu buraya geldi, afiyet olsun.",by:"Elif",voices:{Elif:"elif-31e426ebcbbe.m4a"}},{text:"Ye i\xE7, g\xFC\xE7 topla, daha \xE7ok terleyeceksin.",by:"Murat",voices:{Murat:"murat-5cec95f0e485.m4a"}}]},sohbet:{pisti:[[{text:"Gen\xE7ken bir oturu\u015Fta alt\u0131 pi\u015Fti yapm\u0131\u015Ft\u0131m.",by:"Murat",voices:{Murat:"murat-acd6b3b07093.m4a"}},{text:"Ge\xE7en hafta be\u015Fti o, her anlat\u0131\u015Fta art\u0131yor.",by:"Kemal",voices:{Kemal:"kemal-4d858f3341d1.m4a"}},{text:"Seneye ona var\u0131r, bekleyin.",by:"Elif",voices:{Elif:"elif-c196d1c49a02.m4a"}}],[{text:"Elif, benim k\xE2\u011F\u0131tlara m\u0131 bak\u0131yorsun sen?",by:"Kemal",voices:{Kemal:"kemal-c23115616464.m4a"}},{text:"Bakmama gerek yok, y\xFCz\xFCnden okunuyor.",by:"Elif",voices:{Elif:"elif-6e9d17e19ed3.m4a"}}]],ortak:[[{text:"Murat abi, dizin nas\u0131l oldu?",by:"Kemal",voices:{Kemal:"kemal-c881057758b6.m4a"}},{text:"Ya\u011Fmur ya\u011Facak diyor, hava durumundan iyi \xE7al\u0131\u015F\u0131yor.",by:"Murat",voices:{Murat:"murat-499f72e41514.m4a"}},{text:"Aman, \xE7ama\u015F\u0131rlar\u0131 toplayay\u0131m o zaman!",by:"Elif",voices:{Elif:"elif-36c0c9b15b9d.m4a"}}],[{text:"Kemal, borcunu ne zaman \xF6d\xFCyorsun?",by:"Elif",voices:{Elif:"elif-6a2cf5f30c45.m4a"}},{text:"Hangi bor\xE7? Ben onu hediye sanm\u0131\u015Ft\u0131m.",by:"Kemal",voices:{Kemal:"kemal-6ad7c97be630.m4a"}},{text:"Yazboza yazd\u0131k onu, hediye de\u011Fil.",by:"Murat",voices:{Murat:"murat-e1678381e38f.m4a"}}],[{text:"Masada d\xF6rt bardak vard\u0131, biri nerede?",by:"Elif",voices:{Elif:"elif-1620b917a055.m4a"}},{text:"Murat abi i\xE7ti, ben g\xF6rmedim.",by:"Kemal",voices:{Kemal:"kemal-2cc2b4c3b374.m4a"}},{text:"G\xF6rmediysen nereden biliyorsun?",by:"Murat",voices:{Murat:"murat-259b4762b246.m4a"}}],[{text:"Kaybeden s\xFCp\xFCr\xFCr buray\u0131, ona g\xF6re.",by:"Murat",voices:{Murat:"murat-a906f760f5a6.m4a"}},{text:"O zaman s\xFCp\xFCrgeyi Elif'e verin.",by:"Kemal",voices:{Kemal:"kemal-27b2ecf1c4c2.m4a"}},{text:"S\xFCp\xFCrge sana daha \xE7ok yak\u0131\u015F\u0131r Kemal.",by:"Elif",voices:{Elif:"elif-3e7f1df7954d.m4a"}}],[{text:"D\xFCnk\xFC ma\xE7\u0131 g\xF6rd\xFCn\xFCz m\xFC?",by:"Kemal",voices:{Kemal:"kemal-960c2bb638c0.m4a"}},{text:"G\xF6rmez olayd\u0131m, doksan dakika tansiyon \xF6l\xE7t\xFCm.",by:"Murat",voices:{Murat:"murat-0fccf714d6aa.m4a"}}],[{text:"Lan Kemal, \xE7ay\u0131m\u0131 sen mi i\xE7tin?",by:"Murat",argo:!0,voices:{Murat:"murat-32e2912a028a.m4a"}},{text:"\u015Eerefsizim ben de\u011Filim abi!",by:"Kemal",argo:!0,voices:{Kemal:"kemal-9bc52ec33ad4.m4a"}},{text:"A\u011Fz\u0131nda \xE7ay, bir de yemin ediyor.",by:"Elif",argo:!0,voices:{Elif:"elif-136732a6ab21.m4a"}}],[{text:"B\xF6yle elin ben taa... neyse, masada han\u0131m var.",by:"Kemal",argo:!0,voices:{Kemal:"kemal-2fe224e7eca6.m4a"}},{text:"\xC7ekinme Kemal, ben senden beter s\xF6verim.",by:"Elif",argo:!0,voices:{Elif:"elif-675c73a98500.m4a"}}],[{text:"Elif, sen anlars\u0131n, bana bir telefon bak.",by:"Kemal",voices:{Kemal:"kemal-dd9a59f04a08.m4a"}},{text:"Kemal, sendeki telefon h\xE2l\xE2 tu\u015Flu.",by:"Elif",voices:{Elif:"elif-f02d1bb5d81b.m4a"}},{text:"Olsun, \u015Farj\u0131 bir hafta gidiyor.",by:"Kemal",voices:{Kemal:"kemal-6044076fd541.m4a"}}],[{text:"Pazardan karpuz ald\u0131m, kabak \xE7\u0131kt\u0131.",by:"Murat",voices:{Murat:"murat-cd47179f0c4f.m4a"}},{text:"Abi k\u0131\u015F g\xFCn\xFC karpuz mu olur?",by:"Kemal",voices:{Kemal:"kemal-d97b5ddf6ba3.m4a"}},{text:"Ben de onu diyorum i\u015Fte.",by:"Murat",voices:{Murat:"murat-b5eed224b171.m4a"}}],[{text:"Murat abi, bana bir ak\u0131l ver.",by:"Kemal",voices:{Kemal:"kemal-9139800be0f0.m4a"}},{text:"Akl\u0131m olsa bu masada ne i\u015Fim var?",by:"Murat",voices:{Murat:"murat-628c692dfff3.m4a"}}],[{text:"\xC7ayc\u0131 bize k\xFCsm\xFC\u015F, duydunuz mu?",by:"Elif",voices:{Elif:"elif-35bae2ebca6a.m4a"}},{text:"Niye, ne yapt\u0131k ki?",by:"Kemal",voices:{Kemal:"kemal-a2b89b209071.m4a"}},{text:"\xDC\xE7 haftad\u0131r hesab\u0131 \xF6demiyorsun Kemal.",by:"Elif",voices:{Elif:"elif-1d9a5274750c.m4a"}}],[{text:"Bizim han\u0131m rejim yap\u0131yor, ben zay\u0131flad\u0131m.",by:"Murat",voices:{Murat:"murat-17b730afa42d.m4a"}},{text:"O nas\u0131l oluyor abi?",by:"Kemal",voices:{Kemal:"kemal-4c03c13596ba.m4a"}},{text:"Evde yemek yok, ondan.",by:"Murat",voices:{Murat:"murat-bc3b5962202d.m4a"}}],[{text:"Ben yar\u0131n i\u015Fe erken gidece\u011Fim, ona g\xF6re.",by:"Kemal",voices:{Kemal:"kemal-1019480e8165.m4a"}},{text:"Sen iki senedir i\u015Fsizsin Kemal.",by:"Elif",voices:{Elif:"elif-68f35be73ef8.m4a"}},{text:"Olsun, al\u0131\u015Fkanl\u0131k.",by:"Kemal",voices:{Kemal:"kemal-26c9fe903023.m4a"}}],[{text:"Murat abi, gen\xE7ken \xE7ok yak\u0131\u015F\u0131kl\u0131ym\u0131\u015Fs\u0131n.",by:"Elif",voices:{Elif:"elif-5ccec98397be.m4a"}},{text:"H\xE2l\xE2 \xF6yleyim, buran\u0131n \u0131\u015F\u0131\u011F\u0131 k\xF6t\xFC.",by:"Murat",voices:{Murat:"murat-b38f48b440ad.m4a"}}],[{text:"Yaz\u0131n k\xF6ye gelin, hepiniz davetlisiniz.",by:"Kemal",voices:{Kemal:"kemal-0cf748f8796f.m4a"}},{text:"Ge\xE7en yaz da dedin, kap\u0131da kald\u0131k.",by:"Murat",voices:{Murat:"murat-d4cd7daa3645.m4a"}}],[{text:"Ulan kim yedi benim simidimi?",by:"Kemal",argo:!0,voices:{Kemal:"kemal-c5e27761f36c.m4a"}},{text:"Ben yedim, \xE7ok da g\xFCzeldi.",by:"Elif",argo:!0,voices:{Elif:"elif-e89a81ba7c52.m4a"}},{text:"Afiyet olsun da lan, insan bir sorar!",by:"Kemal",argo:!0,voices:{Kemal:"kemal-3cc8e16d8b6c.m4a"}}],[{text:"Lan Kemal, \xE7ek \u015Fu aya\u011F\u0131n\u0131 aya\u011F\u0131m\u0131n \xFCst\xFCnden!",by:"Murat",argo:!0,voices:{Murat:"murat-00bbe40db2a9.m4a"}},{text:"O benim de\u011Fil abi, masan\u0131n aya\u011F\u0131.",by:"Kemal",argo:!0,voices:{Kemal:"kemal-1f4c4115ef64.m4a"}}],[{text:"Elif, sen hile yap\u0131yorsun, yemin ederim.",by:"Kemal",argo:!0,voices:{Kemal:"kemal-80d175fdc7ba.m4a"}},{text:"Yap\u0131yorsam kan\u0131tla ulan!",by:"Elif",argo:!0,voices:{Elif:"elif-727bb49a14f3.m4a"}},{text:"Kavga etmeyin, \xE7aylar d\xF6k\xFClecek.",by:"Murat",argo:!0,voices:{Murat:"murat-0db05d6b0a94.m4a"}}],[{text:"Hassiktir, c\xFCzdan\u0131 evde unutmu\u015Fum!",by:"Kemal",kufur:!0,voices:{Kemal:"kemal-cd4e2c14b578.m4a"}},{text:"Siktir git Kemal, her hafta ayn\u0131 numara.",by:"Murat",kufur:!0,voices:{Murat:"murat-b552fe0090e4.m4a"}},{text:"Yaz\u0131n deftere, ka\xE7amaz bir yere.",by:"Elif",kufur:!0,voices:{Elif:"elif-8d10c46caaf7.m4a"}}],[{text:"Kemal, a\u011Fz\u0131n \xE7ok bozuk senin.",by:"Elif",kufur:!0,voices:{Elif:"elif-213abdaad256.m4a"}},{text:"Ne olacak lan, kahve buras\u0131!",by:"Kemal",kufur:!0,voices:{Kemal:"kemal-15d3cacfdc4c.m4a"}},{text:"Hakl\u0131s\u0131n, zaten bok gibi oynuyorsun.",by:"Elif",kufur:!0,voices:{Elif:"elif-05ce24e3e86b.m4a"}}],[{text:"E\u015F\u015Fo\u011Flue\u015Fek yine \xE7\xF6p\xFCn\xFC benim kap\u0131ya koymu\u015F.",by:"Murat",kufur:!0,voices:{Murat:"murat-d311aece6c91.m4a"}},{text:"Kim abi, s\xF6yle d\xF6velim.",by:"Kemal",kufur:!0,voices:{Kemal:"kemal-9a1722c21886.m4a"}},{text:"\xDCst kattaki herif, iki metre boyu var.",by:"Murat",kufur:!0,voices:{Murat:"murat-6e57c17127a0.m4a"}},{text:"Siktir et abi, \xE7\xF6p dedi\u011Fin nedir ki.",by:"Kemal",kufur:!0,voices:{Kemal:"kemal-1220716fe50f.m4a"}}],[{text:"Murat abi, sen hi\xE7 k\xFCfretmezsin de\u011Fil mi?",by:"Kemal",kufur:!0,voices:{Kemal:"kemal-8af46a63e5da.m4a"}},{text:"Siktir lan, \xF6n\xFCne bak.",by:"Murat",kufur:!0,voices:{Murat:"murat-61f18cc43388.m4a"}}]]}};var Ot=gr.pisti,Ft=gr.okey,Fa=gr.muhabbet,pc=gr.sohbet,fc=i=>new Promise(e=>setTimeout(e,i)),Ua=i=>i[Math.floor(Math.random()*i.length)],Oa=class{constructor(e,t){this.sound=e;this.show=t}sound;show;voicesOn=!0;argoOn=!0;swearingOn=!0;bots=new Map;recent=[];busyUntil=0;lastSpoken=-1e9;open=new Map;session=0;conversation=0;get seats(){return[...this.bots.keys()]}configure(e){this.bots=e}clear(){this.session++,this.conversation++,this.busyUntil=0;for(let e of this.open.keys())this.show(e,null);this.open.clear()}isClean(e){return(this.argoOn||!e.argo)&&(this.swearingOn||!e.kufur)}allowed(e,t){return(!e.by||e.by===t)&&this.isClean(e)}say(e,t,{chance:n=1,after:s=0,idle:r=!1}={}){let a=this.bots.get(e);if(!a||Math.random()>=n||r&&performance.now()-this.lastSpoken<7e3)return;this.conversation++;let o=t.filter(u=>this.allowed(u,a)),l=o.filter(u=>u.voices[a]),c=this.freshest(l.length?l:o);c&&this.speak(e,c,s)}someone(e,t,n={}){let s=Ua(this.seats.filter(r=>!e.includes(r)));s!==void 0&&this.say(s,t,n)}freshest(e){return Ua(e.filter(t=>!this.recent.includes(t.text)))??[...e].sort((t,n)=>this.recent.indexOf(t.text)-this.recent.indexOf(n.text))[0]}async speak(e,t,n,s){let r=this.bots.get(e),a=this.session,o=performance.now(),l=t.voices[r];this.recent=[...this.recent.filter(d=>d!==t.text),t.text].slice(-70);let c=l&&this.voicesOn?await this.sound.loadClip(`voices/${l}`):null;if(a!==this.session)return!1;let u=o+n*1e3,h=Math.max(u,this.busyUntil,performance.now());return h>u+5e3||(this.lastSpoken=h,c&&(this.busyUntil=h+c.duration*1e3+250),await fc(Math.max(0,h-performance.now())),a!==this.session||s&&!s())?!1:(c&&this.sound.playClip(c),this.bubble(e,t.text,c?c.duration*1e3+400:0),await fc(c?c.duration*1e3:1200+t.text.length*45),!0)}bubble(e,t,n=0){this.show(e,t);let s=this.session,r=performance.now();this.open.set(e,r),setTimeout(()=>{s!==this.session||this.open.get(e)!==r||(this.open.delete(e),this.show(e,null))},Math.max(1700+t.length*45,n))}async chat(e){let t=performance.now(),n=[...this.bots.values()];if(t<this.busyUntil||t-this.lastSpoken<6e3||this.open.size)return;let s=[...e,...Fa.solo.map(u=>[u])].filter(u=>u.every(h=>n.includes(h.by??"")&&this.isClean(h))),r=s.filter(u=>!this.recent.includes(u[0].text)),a=Math.random()<.5,o=Ua(r.filter(u=>u.length>1===a))??Ua(r)??s.sort((u,h)=>this.recent.indexOf(u[0].text)-this.recent.indexOf(h[0].text))[0];if(!o)return;let l=++this.conversation,c=()=>l===this.conversation;for(let u of o){let h=this.seats.find(d=>this.bots.get(d)===u.by);if(h===void 0||!c()||!await this.speak(h,u,.1,c))return;await fc(350)}}};var Ba=["Hadi ustam, \xE7ay so\u011Fudu!","Eline sa\u011Fl\u0131k!","Vay be!","T\xFCh be!","Yaz oraya, yaz!","Helal olsun!","Bu el benim.","Ulan ne oynad\u0131n be!","Hay ben b\xF6yle elin\u2026","R\xF6van\u015F isterim!","\xC7aylar benden!","Eyvallah!","Ulan yine mi sen!","At art\u0131k, a\u011Fa\xE7 olduk!","Kapak olsun!","\u015Eans\u0131na t\xFCk\xFCreyim!"],J={brand:"Ev K\u0131raathanesi",pisti:"Pi\u015Fti",okey:"101 Okey",you:"Sen",start:"Oyunu Ba\u015Flat",sit:"Masaya Otur",waitHost:i=>`${i} oyunu ba\u015Flat\u0131nca oynars\u0131n\u0131z.`,name:"Ad\u0131n",namePlaceholder:"Masada g\xF6r\xFCnecek ad\u0131n",nameTitle:i=>i?`${i} seni masaya \xE7a\u011F\u0131r\u0131yor`:"Masaya otur",code:"Masa kodu",copy:"Linki kopyala",copied:"Kopyaland\u0131",whatsapp:"WhatsApp'tan \xE7a\u011F\u0131r",share:"Payla\u015F",seats:"Masadakiler",bot:"Bot",empty:"Kimse gelmezse yerine bot oynar",host:"masay\u0131 kuran",away:"ba\u011Flant\u0131s\u0131 koptu",moveHere:"Buraya otur",swapSeat:"Yer de\u011Fi\u015F",kick:"Kald\u0131r",shareText:i=>`Ev K\u0131raathanesi'nde ${i} masas\u0131 kurdum, gel otural\u0131m:`,leave:"Masadan Kalk",menu:"Masa Ayarlar\u0131",backToTable:"Masaya D\xF6n",quitGame:"Oyunu Bitir",customize:"\xD6zelle\u015Ftir",done:"Bitti",talk:"Laf at",fullscreen:"Tam ekran",confirmLeave:"Kalkarsan yerine bot oynar.",confirmQuit:"Oyun yar\u0131da kal\u0131r, puanlar silinir.",yes:"Evet",no:"Vazge\xE7",deck:i=>`Destede ${i} kart`,playingTo:i=>`${i} olan al\u0131r`,stock:i=>`Ortada ${i} ta\u015F`,hand:(i,e)=>`${i}. el / ${e}`,bar:(i,e)=>`Baraj ${i} \xB7 ${e} \xE7ift`,pickCard:"S\u0131ra sende: bir kart se\xE7",drawTile:"S\u0131ra sende: ta\u015F \xE7ek",throwTile:"At bakal\u0131m ta\u015F\u0131n\u0131",turnOf:i=>`S\u0131ra ${i} oyuncusunda`,botPlays:"Yerine bot oynuyor",here:"Buraday\u0131m",handOver:"El bitti",tilesOut:"Ta\u015F t\xFCkendi",nextHand:"S\u0131radaki El",waitingOthers:(i,e)=>`Di\u011Ferleri bekleniyor (${i}/${e})`,newGame:"Yeni Oyun",hostStarts:i=>`Yeni oyunu ${i} a\xE7ar`,youWon:"Kazand\u0131n, \xE7aylar onlardan!",teamWon:"Kazand\u0131n\u0131z, \xE7aylar onlardan!",won:i=>`Oyunu ${i} ald\u0131`,tie:i=>`Berabere: ${i}`,sheet:"Yazboz",closeSheet:"Kapat",kantin:"Kantin",kantinHello:"Ho\u015F geldin, ne i\xE7ersin?",fromStove:"\xC7ay oca\u011F\u0131ndan",forTable:"Masana demirba\u015F",owned:"Masanda",coins:"marka",toKantin:"Kantine U\u011Fra",prize:i=>`Kazanana ${i} marka`,treatedBy:i=>`${i} masaya \xE7ay s\xF6yledi!`,felt:"Masa Rengi",wood:"Masa Kenar\u0131",pattern:"Kart Arkas\u0131 Deseni",back:"Kart Arkas\u0131 Rengi",face:"Kart Y\xFCz\xFC",volume:"Ses",muted:"Kapal\u0131",voices:"Botlar sesli konu\u015Fsun",argo:"Kahve argosu olsun",kufur:"K\xFCf\xFCr de olsun (18+)",reset:"G\xF6r\xFCn\xFCm\xFC S\u0131f\u0131rla",rotate:"Masay\u0131 rahat g\xF6rmek i\xE7in telefonu yan \xE7evir",offline:"Ba\u011Flant\u0131 koptu, yeniden ba\u011Flan\u0131yor\u2026",goHome:"K\u0131raathaneye D\xF6n",noWebGL:"Bu oyun 3D grafik (WebGL) istiyor. Taray\u0131c\u0131nda kapal\u0131 g\xF6r\xFCn\xFCyor; g\xFCncel bir taray\u0131c\u0131yla deneyebilirsin.",noScript:"Ba\u011Flant\u0131 dosyas\u0131 y\xFCklenemedi. Sayfay\u0131 yenile; reklam engelleyicin varsa bu sayfada kapat.",open:{seri:"Elini A\xE7",cift:"\xC7iftten A\xE7"},lay:{seri:"Per \u0130ndir",cift:"\xC7ift \u0130ndir"},work:"\u0130\u015Fle",autoWork:"Oto \u0130\u015Fle",giveBack:"Geri Koy (+101)",throw:"Ta\u015F\u0131 At",sortSeries:`Seri
Diz`,sortPairs:`\xC7ift
Diz`,detail(i){let e=[`${i.kart} kart${i.cok?" +3":""}`];return i.pisti&&e.push(`${i.pisti} pi\u015Fti +${i.pisti*10}`),i.vpisti&&e.push(`valeli pi\u015Fti +${i.vpisti*20}`),i.as&&e.push(`${i.as} as`),i.vale&&e.push(`${i.vale} vale`),i.sinek&&e.push("sinek 2 +2"),i.karo&&e.push("karo 10 +3"),e.join(" \xB7 ")}},Nh={pisti:[{key:"kisi",title:"Ka\xE7 ki\u015Fi?",options:[{value:2,title:"1'e 1"},{value:4,title:"4 Ki\u015Fi"}],detail:i=>i===2?"Tek rakip.":"Herkes kendine oynar."},{key:"hedef",title:"Oyun ka\xE7ta bitsin?",options:[51,101,151,201].map(i=>({value:i,title:String(i)})),detail:i=>`${i} puana ula\u015Fan kazan\u0131r.`}],okey:[{key:"el",title:"Ka\xE7 el d\xF6nelim?",options:[3,5,7,9,11].map(i=>({value:i,title:`${i} El`})),detail:()=>"Son elde cezas\u0131 en az olan kazan\u0131r."},{key:"esli",title:"Tek mi, e\u015Fli mi?",options:[{value:!1,title:"Tekli"},{value:!0,title:"E\u015Fli"}],detail:(i,e)=>i?`Kar\u015F\u0131ndaki ${e[2]??""} e\u015Fin; cezalar Biz ve Onlar diye yaz\u0131l\u0131r.`:"Herkes kendi hesab\u0131na."},{key:"yardim",title:"Yard\u0131m olsun mu?",options:[{value:!0,title:"Yard\u0131ml\u0131"},{value:!1,title:"Yard\u0131ms\u0131z"}],detail:i=>i?"Istaka dizilir, okey ters durur, i\u015Flekler tek d\xFC\u011Fmeyle i\u015Flenir.":"Hesap da dizmek de sizde. \u0130ki kez dokundu\u011Fun ta\u015F ters d\xF6ner."},{key:"katlama",title:"Katlama",options:[{value:!1,title:"Katlamas\u0131z"},{value:!0,title:"Katlamal\u0131"}],detail:i=>i?"Sonraki a\xE7an, son a\xE7\u0131lan\u0131n \xFCst\xFCne \xE7\u0131kmak zorunda.":"Baraj hep 101 ya da 5 \xE7ift."}]};var ms=class{constructor(e,t,n){this.d=e;this.stage=t;this.state=n,this.desk=new mc(e,t,()=>this.isPlaying,()=>this.state.koltuklar.map((s,r)=>r).slice(1)),document.addEventListener("visibilitychange",()=>{document.hidden||this.hurry()})}d;stage;state;deadline=null;reward=null;desk;abort=new AbortController;waiting=[];isRunning=!1;timers=[];get isPlaying(){return this.state.evre==="oyun"}get isMyTurn(){return this.isPlaying&&!this.isRunning&&this.state.m?.sira===0}get names(){return this.state.koltuklar.map((e,t)=>t===0?J.you:e.ad)}start(e){this.accept(e,performance.now()),this.jump(),this.every(()=>6e3+Math.random()*7e3,()=>{this.isPlaying&&this.d.isAtTable()&&this.d.talk.chat([...pc.ortak,...this.state.oyun==="pisti"?pc.pisti:[]])}),this.d.changed()}every(e,t){let n=this.timers.length,s=()=>{this.timers[n]=setTimeout(()=>{t(),s()},e())};s()}receive(e){this.waiting.push({state:e,at:performance.now()}),this.waiting.length>4&&this.hurry(),this.pump()}hurry(){this.waiting.length&&this.abort.abort(new DOMException("Son duruma atland\u0131","AbortError"))}async pump(){if(!this.isRunning){for(this.isRunning=!0;this.waiting.length;){let{state:e,at:t}=this.waiting.shift(),n=e.no===this.state.no+1&&e.olay.length>0;if(this.abort.signal.aborted&&(this.abort=new AbortController),n&&!document.hidden&&this.waiting.length<4){this.configure(e);try{await this.play(e,this.abort.signal),this.accept(e,t),this.settle()}catch(s){s instanceof DOMException&&s.name==="AbortError"||console.error(s),this.accept(e,t),this.jump()}}else{let s=e.no===this.state.no&&e.evre===this.state.evre;this.accept(e,t),s||this.jump()}}this.isRunning=!1,this.d.changed()}}accept(e,t){let n=this.isPlaying;if(this.state=e,this.deadline=e.kalan===null?null:t+e.kalan,this.configure(e),this.isPlaying&&!n&&e.m?.el_no===1&&e.olay.length&&(this.reward=null,this.desk.startGame()),e.evre!=="son")this.reward=null;else if(!this.reward){let s=this.prize(e);s&&this.d.wallet.earn(s.total,`${e.kod}:${e.no}`)&&(this.reward=s,this.d.sound.play("coins",.3))}}configure(e){this.d.talk.configure(new Map(e.koltuklar.flatMap((t,n)=>n&&t.bot?[[n,t.ad]]:[]))),this.seat(e.koltuklar.map((t,n)=>n?t.ad:J.you))}moment(e){let{talk:t,toast:n,sound:s}=this.d,r=this.state.koltuklar[e.k];if(r){if(e.t==="laf")return t.bubble(e.k,Ba[e.i]??"");s.play("serve",.4),this.desk.round(e.k),e.k&&n(J.treatedBy(r.ad)),t.seats.filter(a=>a!==e.k).sort(()=>Math.random()-.5).forEach((a,o)=>t.say(a,Fa.treated,{after:.8+o*.4}))}}async act(e,t={}){let n=await this.d.link.send(e,t);return(n.hata||n.uyari)&&this.d.toast(n.hata??n.uyari),n}},mc=class{constructor(e,t,n,s){this.d=e;this.stage=t;this.isPlaying=n;this.rivals=s;t.kantin.showKeepsakes(e.wallet.keepsakes)}d;stage;isPlaying;rivals;message=J.kantinHello;treat=null;portion=0;hasServed=!1;startGame(){this.hasServed=!1,this.stage.kantin.clearRivals()}obstacle(e){if(this.d.wallet.keepsakes.includes(e.id))return"O zaten masanda duruyor.";if(e.kind==="round"){if(!this.isPlaying())return"\xD6nce oyun ba\u015Flas\u0131n, kime \u0131smarlayacaks\u0131n?";if(this.hasServed)return"\xC7aylar\u0131 taze g\xF6t\xFCrd\xFCm, i\xE7sinler."}else if(e.kind!=="keepsake"&&this.portion>0)return"\xD6n\xFCndekini bitir, tazesi gelir.";return this.d.wallet.balance>=e.price?null:"Kesen yetmedi. Bir oyun al da gel."}async order(e){let{sound:t,wallet:n,talk:s,link:r}=this.d,a=this.obstacle(e);if(a){this.message=a;return}if(e.kind==="round"){this.hasServed=!0;let o=await r.send("ikram",{u:e.id});if(!o.tamam){this.hasServed=!1,this.message=o.hata??"Olmad\u0131.";return}}n.buy(e)&&(t.play("coins"),e.kind==="keepsake"?(this.stage.kantin.showKeepsakes(n.keepsakes),this.message="Hay\u0131rl\u0131 olsun, g\xFCle g\xFCle kullan!"):e.kind==="round"?this.message="Masaya \xE7aylar geliyor, kesene bereket!":(t.play("serve",.4),this.bring(e.id),this.message=`${e.title} masanda. T\u0131klad\u0131k\xE7a ${e.kind==="drink"?"i\xE7ersin":"yersin"}.`,this.isPlaying()&&s.someone([],Fa.orderedAlone,{chance:.8,after:.8})))}bring(e){this.treat=e,this.portion=si,this.stage.kantin.showTreat(e,si,!0)}round(e){this.stage.kantin.serveRivals(this.rivals().filter(t=>t!==e)),e&&!this.portion&&this.bring("tea")}nibble(){!this.treat||!this.portion||(this.portion--,this.d.sound.play(Ph(this.treat).kind==="drink"?"sip":"bite"),this.stage.kantin.showTreat(this.treat,this.portion,!1))}};var vd=0,iu=1,xd=2;var is=1,_d=2,qs=3,Ni=0,sn=1,rn=2,ss=0,Ys=1,su=2,ru=3,au=4,bd=5;var rs=100,Md=101,Sd=102,Ed=103,Td=104,wd=200,Ad=201,Rd=202,Cd=203,ou=204,lu=205,Pd=206,Id=207,kd=208,Ld=209,Nd=210,Dd=211,Ud=212,Od=213,Fd=214,_o=0,bo=1,Mo=2,Ns=3,So=4,Eo=5,To=6,wo=7,nl=0,Bd=1,zd=2,Zn=0,cu=1,uu=2,hu=3,du=4,fu=5,pu=6,mu=7;var gu=300,pi=301,Di=302,as=303,aa=304,Ds=1e3,Hn=1001,Ao=1002,wt=1003,il=1004;var yu=1005;var en=1006,Hd=1007;var os=1008;var un=1009,vu=1010,xu=1011,$s=1012,sl=1013,Ln=1014,bn=1015,Nn=1016,rl=1017,al=1018,ls=1020,_u=35902,bu=35899,Mu=1021,Su=1022,Dn=1023,Wn=1026,Jn=1027,Eu=1028,ol=1029,Ui=1030,ll=1031;var cl=1033,oa=33776,la=33777,ca=33778,ua=33779,ul=35840,hl=35841,dl=35842,fl=35843,pl=36196,ml=37492,gl=37496,yl=37488,vl=37489,ha=37490,xl=37491,_l=37808,bl=37809,Ml=37810,Sl=37811,El=37812,Tl=37813,wl=37814,Al=37815,Rl=37816,Cl=37817,Pl=37818,Il=37819,kl=37820,Ll=37821,Nl=36492,Dl=36494,Ul=36495,Ol=36283,Fl=36284,da=36285,Bl=36286;var Ar=2300,Ro=2301,vo=2302,Wc=2303,Xc=2400,Kc=2401,qc=2402;var Gd=3200;var fa=0,Vd=1,mi="",Yt="srgb",Rr="srgb-linear",Cr="linear",ht="srgb";var xo=7680;var Wd=519,Xd=512,Kd=513,qd=514,Tu=515,Yd=516,$d=517,wu=518,Au=519,Ru=35044;var Cu="300 es",xn=2e3,Us=2001;function Ep(i){for(let e=i.length-1;e>=0;--e)if(i[e]>=65535)return!0;return!1}var Tp={Int8Array,Uint8Array,Uint8ClampedArray,Int16Array,Uint16Array,Int32Array,Uint32Array,Float32Array,Float64Array};typeof Float16Array<"u"&&(Tp.Float16Array=Float16Array);function wp(i){return ArrayBuffer.isView(i)&&!(i instanceof DataView)}function Pr(i){return document.createElementNS("http://www.w3.org/1999/xhtml",i)}function Zd(){let i=Pr("canvas");return i.style.display="block",i}var Dh={},Os=null;function Ir(...i){let e="THREE."+i.shift();Os?Os("log",e,...i):console.log(e,...i)}function Jd(i){let e=i[0];if(typeof e=="string"&&e.startsWith("TSL:")){let t=i[1];t&&t.isStackTrace?i[0]+=" "+t.getLocation():i[1]='Stack trace not available. Enable "THREE.Node.captureStackTrace" to capture stack traces.'}return i}function Ge(...i){i=Jd(i);let e="THREE."+i.shift();if(Os)Os("warn",e,...i);else{let t=i[0];t&&t.isStackTrace?console.warn(t.getError(e)):console.warn(e,...i)}}function Fe(...i){i=Jd(i);let e="THREE."+i.shift();if(Os)Os("error",e,...i);else{let t=i[0];t&&t.isStackTrace?console.error(t.getError(e)):console.error(e,...i)}}function Gn(...i){let e=i.join(" ");e in Dh||(Dh[e]=!0,Ge(...i))}function jd(i,e,t){return new Promise(function(n,s){function r(){switch(i.clientWaitSync(e,i.SYNC_FLUSH_COMMANDS_BIT,0)){case i.WAIT_FAILED:s();break;case i.TIMEOUT_EXPIRED:setTimeout(r,t);break;default:n()}}setTimeout(r,t)})}var Qd={[_o]:_o,[Mo]:To,[So]:So,[Ns]:Eo,[bo]:bo,[To]:Mo,[wo]:wo,[Eo]:Ns},Xn=class{addEventListener(e,t){this._listeners===void 0&&(this._listeners={});let n=this._listeners;n[e]===void 0&&(n[e]=[]),n[e].indexOf(t)===-1&&n[e].push(t)}hasEventListener(e,t){let n=this._listeners;return n===void 0?!1:n[e]!==void 0&&n[e].indexOf(t)!==-1}removeEventListener(e,t){let n=this._listeners;if(n===void 0)return;let s=n[e];if(s!==void 0){let r=s.indexOf(t);r!==-1&&s.splice(r,1)}}dispatchEvent(e){let t=this._listeners;if(t===void 0)return;let n=t[e.type];if(n!==void 0){e.target=this;let s=n.slice(0);for(let r=0,a=s.length;r<a;r++)s[r].call(this,e);e.target=null}}},Kt=["00","01","02","03","04","05","06","07","08","09","0a","0b","0c","0d","0e","0f","10","11","12","13","14","15","16","17","18","19","1a","1b","1c","1d","1e","1f","20","21","22","23","24","25","26","27","28","29","2a","2b","2c","2d","2e","2f","30","31","32","33","34","35","36","37","38","39","3a","3b","3c","3d","3e","3f","40","41","42","43","44","45","46","47","48","49","4a","4b","4c","4d","4e","4f","50","51","52","53","54","55","56","57","58","59","5a","5b","5c","5d","5e","5f","60","61","62","63","64","65","66","67","68","69","6a","6b","6c","6d","6e","6f","70","71","72","73","74","75","76","77","78","79","7a","7b","7c","7d","7e","7f","80","81","82","83","84","85","86","87","88","89","8a","8b","8c","8d","8e","8f","90","91","92","93","94","95","96","97","98","99","9a","9b","9c","9d","9e","9f","a0","a1","a2","a3","a4","a5","a6","a7","a8","a9","aa","ab","ac","ad","ae","af","b0","b1","b2","b3","b4","b5","b6","b7","b8","b9","ba","bb","bc","bd","be","bf","c0","c1","c2","c3","c4","c5","c6","c7","c8","c9","ca","cb","cc","cd","ce","cf","d0","d1","d2","d3","d4","d5","d6","d7","d8","d9","da","db","dc","dd","de","df","e0","e1","e2","e3","e4","e5","e6","e7","e8","e9","ea","eb","ec","ed","ee","ef","f0","f1","f2","f3","f4","f5","f6","f7","f8","f9","fa","fb","fc","fd","fe","ff"];var gc=Math.PI/180,kr=180/Math.PI;function Oi(){let i=Math.random()*4294967295|0,e=Math.random()*4294967295|0,t=Math.random()*4294967295|0,n=Math.random()*4294967295|0;return(Kt[i&255]+Kt[i>>8&255]+Kt[i>>16&255]+Kt[i>>24&255]+"-"+Kt[e&255]+Kt[e>>8&255]+"-"+Kt[e>>16&15|64]+Kt[e>>24&255]+"-"+Kt[t&63|128]+Kt[t>>8&255]+"-"+Kt[t>>16&255]+Kt[t>>24&255]+Kt[n&255]+Kt[n>>8&255]+Kt[n>>16&255]+Kt[n>>24&255]).toLowerCase()}function Qe(i,e,t){return Math.max(e,Math.min(t,i))}function Ap(i,e){return(i%e+e)%e}function yc(i,e,t){return(1-t)*i+t*e}function zl(i){return Math.pow(2,Math.floor(Math.log2(i)))}function Hl(i){switch(i.constructor){case Uint32Array:return 4294967295;case Uint16Array:return 65535;case Uint8Array:case Uint8ClampedArray:return 255;case Int32Array:return 2147483647;case Int16Array:return 32767;case Int8Array:return 127;default:return}}function ef(i,e){if(e.constructor===Float32Array||typeof Float16Array<"u"&&e.constructor===Float16Array)return i;let t=Hl(e);if(t===void 0)throw new Error("THREE.MathUtils: Invalid component type.");return Math.max(i/t,-1)}function tf(i,e){if(e.constructor===Float32Array||typeof Float16Array<"u"&&e.constructor===Float16Array)return i;let t=Hl(e);if(t===void 0)throw new Error("THREE.MathUtils: Invalid component type.");return Math.round(i*t)}var Du=class Du{constructor(e=0,t=0){this.x=e,this.y=t}get width(){return this.x}set width(e){this.x=e}get height(){return this.y}set height(e){this.y=e}set(e,t){return this.x=e,this.y=t,this}setScalar(e){return this.x=e,this.y=e,this}setX(e){return this.x=e,this}setY(e){return this.y=e,this}setComponent(e,t){switch(e){case 0:this.x=t;break;case 1:this.y=t;break;default:throw new Error("THREE.Vector2: index is out of range: "+e)}return this}getComponent(e){switch(e){case 0:return this.x;case 1:return this.y;default:throw new Error("THREE.Vector2: index is out of range: "+e)}}clone(){return new this.constructor(this.x,this.y)}copy(e){return this.x=e.x,this.y=e.y,this}add(e){return this.x+=e.x,this.y+=e.y,this}addScalar(e){return this.x+=e,this.y+=e,this}addVectors(e,t){return this.x=e.x+t.x,this.y=e.y+t.y,this}addScaledVector(e,t){return this.x+=e.x*t,this.y+=e.y*t,this}sub(e){return this.x-=e.x,this.y-=e.y,this}subScalar(e){return this.x-=e,this.y-=e,this}subVectors(e,t){return this.x=e.x-t.x,this.y=e.y-t.y,this}multiply(e){return this.x*=e.x,this.y*=e.y,this}multiplyScalar(e){return this.x*=e,this.y*=e,this}divide(e){return this.x/=e.x,this.y/=e.y,this}divideScalar(e){return this.multiplyScalar(1/e)}applyMatrix3(e){let t=this.x,n=this.y,s=e.elements;return this.x=s[0]*t+s[3]*n+s[6],this.y=s[1]*t+s[4]*n+s[7],this}min(e){return this.x=Math.min(this.x,e.x),this.y=Math.min(this.y,e.y),this}max(e){return this.x=Math.max(this.x,e.x),this.y=Math.max(this.y,e.y),this}clamp(e,t){return this.x=Qe(this.x,e.x,t.x),this.y=Qe(this.y,e.y,t.y),this}clampScalar(e,t){return this.x=Qe(this.x,e,t),this.y=Qe(this.y,e,t),this}clampLength(e,t){let n=this.length();return this.divideScalar(n||1).multiplyScalar(Qe(n,e,t))}floor(){return this.x=Math.floor(this.x),this.y=Math.floor(this.y),this}ceil(){return this.x=Math.ceil(this.x),this.y=Math.ceil(this.y),this}round(){return this.x=Math.round(this.x),this.y=Math.round(this.y),this}roundToZero(){return this.x=Math.trunc(this.x),this.y=Math.trunc(this.y),this}negate(){return this.x=-this.x,this.y=-this.y,this}dot(e){return this.x*e.x+this.y*e.y}cross(e){return this.x*e.y-this.y*e.x}lengthSq(){return this.x*this.x+this.y*this.y}length(){return Math.sqrt(this.x*this.x+this.y*this.y)}manhattanLength(){return Math.abs(this.x)+Math.abs(this.y)}normalize(){return this.divideScalar(this.length()||1)}angle(){return Math.atan2(-this.y,-this.x)+Math.PI}angleTo(e){let t=Math.sqrt(this.lengthSq()*e.lengthSq());if(t===0)return Math.PI/2;let n=this.dot(e)/t;return Math.acos(Qe(n,-1,1))}distanceTo(e){return Math.sqrt(this.distanceToSquared(e))}distanceToSquared(e){let t=this.x-e.x,n=this.y-e.y;return t*t+n*n}manhattanDistanceTo(e){return Math.abs(this.x-e.x)+Math.abs(this.y-e.y)}setLength(e){return this.normalize().multiplyScalar(e)}lerp(e,t){return this.x+=(e.x-this.x)*t,this.y+=(e.y-this.y)*t,this}lerpVectors(e,t,n){return this.x=e.x+(t.x-e.x)*n,this.y=e.y+(t.y-e.y)*n,this}equals(e){return e.x===this.x&&e.y===this.y}fromArray(e,t=0){return this.x=e[t],this.y=e[t+1],this}toArray(e=[],t=0){return e[t]=this.x,e[t+1]=this.y,e}fromBufferAttribute(e,t){return this.x=e.getX(t),this.y=e.getY(t),this}rotateAround(e,t){let n=Math.cos(t),s=Math.sin(t),r=this.x-e.x,a=this.y-e.y;return this.x=r*n-a*s+e.x,this.y=r*s+a*n+e.y,this}random(){return this.x=Math.random(),this.y=Math.random(),this}*[Symbol.iterator](){yield this.x,yield this.y}};Du.prototype.isVector2=!0;var ne=Du,$t=class{constructor(e=0,t=0,n=0,s=1){this.isQuaternion=!0,this._x=e,this._y=t,this._z=n,this._w=s}static slerpFlat(e,t,n,s,r,a,o){let l=n[s+0],c=n[s+1],u=n[s+2],h=n[s+3],d=r[a+0],f=r[a+1],g=r[a+2],y=r[a+3];if(h!==y||l!==d||c!==f||u!==g){let m=l*d+c*f+u*g+h*y;m<0&&(d=-d,f=-f,g=-g,y=-y,m=-m);let p=1-o;if(m<.9995){let x=Math.acos(m),T=Math.sin(x);p=Math.sin(p*x)/T,o=Math.sin(o*x)/T,l=l*p+d*o,c=c*p+f*o,u=u*p+g*o,h=h*p+y*o}else{l=l*p+d*o,c=c*p+f*o,u=u*p+g*o,h=h*p+y*o;let x=1/Math.sqrt(l*l+c*c+u*u+h*h);l*=x,c*=x,u*=x,h*=x}}e[t]=l,e[t+1]=c,e[t+2]=u,e[t+3]=h}static multiplyQuaternionsFlat(e,t,n,s,r,a){let o=n[s],l=n[s+1],c=n[s+2],u=n[s+3],h=r[a],d=r[a+1],f=r[a+2],g=r[a+3];return e[t]=o*g+u*h+l*f-c*d,e[t+1]=l*g+u*d+c*h-o*f,e[t+2]=c*g+u*f+o*d-l*h,e[t+3]=u*g-o*h-l*d-c*f,e}get x(){return this._x}set x(e){this._x=e,this._onChangeCallback()}get y(){return this._y}set y(e){this._y=e,this._onChangeCallback()}get z(){return this._z}set z(e){this._z=e,this._onChangeCallback()}get w(){return this._w}set w(e){this._w=e,this._onChangeCallback()}set(e,t,n,s){return this._x=e,this._y=t,this._z=n,this._w=s,this._onChangeCallback(),this}clone(){return new this.constructor(this._x,this._y,this._z,this._w)}copy(e){return this._x=e.x,this._y=e.y,this._z=e.z,this._w=e.w,this._onChangeCallback(),this}setFromEuler(e,t=!0){let n=e._x,s=e._y,r=e._z,a=e._order,o=Math.cos,l=Math.sin,c=o(n/2),u=o(s/2),h=o(r/2),d=l(n/2),f=l(s/2),g=l(r/2);switch(a){case"XYZ":this._x=d*u*h+c*f*g,this._y=c*f*h-d*u*g,this._z=c*u*g+d*f*h,this._w=c*u*h-d*f*g;break;case"YXZ":this._x=d*u*h+c*f*g,this._y=c*f*h-d*u*g,this._z=c*u*g-d*f*h,this._w=c*u*h+d*f*g;break;case"ZXY":this._x=d*u*h-c*f*g,this._y=c*f*h+d*u*g,this._z=c*u*g+d*f*h,this._w=c*u*h-d*f*g;break;case"ZYX":this._x=d*u*h-c*f*g,this._y=c*f*h+d*u*g,this._z=c*u*g-d*f*h,this._w=c*u*h+d*f*g;break;case"YZX":this._x=d*u*h+c*f*g,this._y=c*f*h+d*u*g,this._z=c*u*g-d*f*h,this._w=c*u*h-d*f*g;break;case"XZY":this._x=d*u*h-c*f*g,this._y=c*f*h-d*u*g,this._z=c*u*g+d*f*h,this._w=c*u*h+d*f*g;break;default:Ge("Quaternion: .setFromEuler() encountered an unknown order: "+a)}return t===!0&&this._onChangeCallback(),this}setFromAxisAngle(e,t){let n=t/2,s=Math.sin(n);return this._x=e.x*s,this._y=e.y*s,this._z=e.z*s,this._w=Math.cos(n),this._onChangeCallback(),this}setFromRotationMatrix(e){let t=e.elements,n=t[0],s=t[4],r=t[8],a=t[1],o=t[5],l=t[9],c=t[2],u=t[6],h=t[10],d=n+o+h;if(d>0){let f=.5/Math.sqrt(d+1);this._w=.25/f,this._x=(u-l)*f,this._y=(r-c)*f,this._z=(a-s)*f}else if(n>o&&n>h){let f=2*Math.sqrt(1+n-o-h);this._w=(u-l)/f,this._x=.25*f,this._y=(s+a)/f,this._z=(r+c)/f}else if(o>h){let f=2*Math.sqrt(1+o-n-h);this._w=(r-c)/f,this._x=(s+a)/f,this._y=.25*f,this._z=(l+u)/f}else{let f=2*Math.sqrt(1+h-n-o);this._w=(a-s)/f,this._x=(r+c)/f,this._y=(l+u)/f,this._z=.25*f}return this._onChangeCallback(),this}setFromUnitVectors(e,t){let n=e.dot(t)+1;return n<1e-8?(n=0,Math.abs(e.x)>Math.abs(e.z)?(this._x=-e.y,this._y=e.x,this._z=0,this._w=n):(this._x=0,this._y=-e.z,this._z=e.y,this._w=n)):(this._x=e.y*t.z-e.z*t.y,this._y=e.z*t.x-e.x*t.z,this._z=e.x*t.y-e.y*t.x,this._w=n),this.normalize()}angleTo(e){return 2*Math.acos(Math.abs(Qe(this.dot(e),-1,1)))}rotateTowards(e,t){let n=this.angleTo(e);if(n===0)return this;let s=Math.min(1,t/n);return this.slerp(e,s),this}identity(){return this.set(0,0,0,1)}invert(){return this.conjugate()}conjugate(){return this._x*=-1,this._y*=-1,this._z*=-1,this._onChangeCallback(),this}dot(e){return this._x*e._x+this._y*e._y+this._z*e._z+this._w*e._w}lengthSq(){return this._x*this._x+this._y*this._y+this._z*this._z+this._w*this._w}length(){return Math.sqrt(this._x*this._x+this._y*this._y+this._z*this._z+this._w*this._w)}normalize(){let e=this.length();return e===0?(this._x=0,this._y=0,this._z=0,this._w=1):(e=1/e,this._x=this._x*e,this._y=this._y*e,this._z=this._z*e,this._w=this._w*e),this._onChangeCallback(),this}multiply(e){return this.multiplyQuaternions(this,e)}premultiply(e){return this.multiplyQuaternions(e,this)}multiplyQuaternions(e,t){let n=e._x,s=e._y,r=e._z,a=e._w,o=t._x,l=t._y,c=t._z,u=t._w;return this._x=n*u+a*o+s*c-r*l,this._y=s*u+a*l+r*o-n*c,this._z=r*u+a*c+n*l-s*o,this._w=a*u-n*o-s*l-r*c,this._onChangeCallback(),this}slerp(e,t){let n=e._x,s=e._y,r=e._z,a=e._w,o=this.dot(e);o<0&&(n=-n,s=-s,r=-r,a=-a,o=-o);let l=1-t;if(o<.9995){let c=Math.acos(o),u=Math.sin(c);l=Math.sin(l*c)/u,t=Math.sin(t*c)/u,this._x=this._x*l+n*t,this._y=this._y*l+s*t,this._z=this._z*l+r*t,this._w=this._w*l+a*t,this._onChangeCallback()}else this._x=this._x*l+n*t,this._y=this._y*l+s*t,this._z=this._z*l+r*t,this._w=this._w*l+a*t,this.normalize();return this}slerpQuaternions(e,t,n){return this.copy(e).slerp(t,n)}random(){let e=2*Math.PI*Math.random(),t=2*Math.PI*Math.random(),n=Math.random(),s=Math.sqrt(1-n),r=Math.sqrt(n);return this.set(s*Math.sin(e),s*Math.cos(e),r*Math.sin(t),r*Math.cos(t))}equals(e){return e._x===this._x&&e._y===this._y&&e._z===this._z&&e._w===this._w}fromArray(e,t=0){return this._x=e[t],this._y=e[t+1],this._z=e[t+2],this._w=e[t+3],this._onChangeCallback(),this}toArray(e=[],t=0){return e[t]=this._x,e[t+1]=this._y,e[t+2]=this._z,e[t+3]=this._w,e}fromBufferAttribute(e,t){return this._x=e.getX(t),this._y=e.getY(t),this._z=e.getZ(t),this._w=e.getW(t),this._onChangeCallback(),this}toJSON(){return this.toArray()}_onChange(e){return this._onChangeCallback=e,this}_onChangeCallback(){}*[Symbol.iterator](){yield this._x,yield this._y,yield this._z,yield this._w}},Uu=class Uu{constructor(e=0,t=0,n=0){this.x=e,this.y=t,this.z=n}set(e,t,n){return n===void 0&&(n=this.z),this.x=e,this.y=t,this.z=n,this}setScalar(e){return this.x=e,this.y=e,this.z=e,this}setX(e){return this.x=e,this}setY(e){return this.y=e,this}setZ(e){return this.z=e,this}setComponent(e,t){switch(e){case 0:this.x=t;break;case 1:this.y=t;break;case 2:this.z=t;break;default:throw new Error("THREE.Vector3: index is out of range: "+e)}return this}getComponent(e){switch(e){case 0:return this.x;case 1:return this.y;case 2:return this.z;default:throw new Error("THREE.Vector3: index is out of range: "+e)}}clone(){return new this.constructor(this.x,this.y,this.z)}copy(e){return this.x=e.x,this.y=e.y,this.z=e.z,this}add(e){return this.x+=e.x,this.y+=e.y,this.z+=e.z,this}addScalar(e){return this.x+=e,this.y+=e,this.z+=e,this}addVectors(e,t){return this.x=e.x+t.x,this.y=e.y+t.y,this.z=e.z+t.z,this}addScaledVector(e,t){return this.x+=e.x*t,this.y+=e.y*t,this.z+=e.z*t,this}sub(e){return this.x-=e.x,this.y-=e.y,this.z-=e.z,this}subScalar(e){return this.x-=e,this.y-=e,this.z-=e,this}subVectors(e,t){return this.x=e.x-t.x,this.y=e.y-t.y,this.z=e.z-t.z,this}multiply(e){return this.x*=e.x,this.y*=e.y,this.z*=e.z,this}multiplyScalar(e){return this.x*=e,this.y*=e,this.z*=e,this}multiplyVectors(e,t){return this.x=e.x*t.x,this.y=e.y*t.y,this.z=e.z*t.z,this}applyEuler(e){return this.applyQuaternion(Uh.setFromEuler(e))}applyAxisAngle(e,t){return this.applyQuaternion(Uh.setFromAxisAngle(e,t))}applyMatrix3(e){let t=this.x,n=this.y,s=this.z,r=e.elements;return this.x=r[0]*t+r[3]*n+r[6]*s,this.y=r[1]*t+r[4]*n+r[7]*s,this.z=r[2]*t+r[5]*n+r[8]*s,this}applyNormalMatrix(e){return this.applyMatrix3(e).normalize()}applyMatrix4(e){let t=this.x,n=this.y,s=this.z,r=e.elements,a=1/(r[3]*t+r[7]*n+r[11]*s+r[15]);return this.x=(r[0]*t+r[4]*n+r[8]*s+r[12])*a,this.y=(r[1]*t+r[5]*n+r[9]*s+r[13])*a,this.z=(r[2]*t+r[6]*n+r[10]*s+r[14])*a,this}applyQuaternion(e){let t=this.x,n=this.y,s=this.z,r=e.x,a=e.y,o=e.z,l=e.w,c=2*(a*s-o*n),u=2*(o*t-r*s),h=2*(r*n-a*t);return this.x=t+l*c+a*h-o*u,this.y=n+l*u+o*c-r*h,this.z=s+l*h+r*u-a*c,this}project(e){return this.applyMatrix4(e.matrixWorldInverse).applyMatrix4(e.projectionMatrix)}unproject(e){return this.applyMatrix4(e.projectionMatrixInverse).applyMatrix4(e.matrixWorld)}transformDirection(e){let t=this.x,n=this.y,s=this.z,r=e.elements;return this.x=r[0]*t+r[4]*n+r[8]*s,this.y=r[1]*t+r[5]*n+r[9]*s,this.z=r[2]*t+r[6]*n+r[10]*s,this.normalize()}divide(e){return this.x/=e.x,this.y/=e.y,this.z/=e.z,this}divideScalar(e){return this.multiplyScalar(1/e)}min(e){return this.x=Math.min(this.x,e.x),this.y=Math.min(this.y,e.y),this.z=Math.min(this.z,e.z),this}max(e){return this.x=Math.max(this.x,e.x),this.y=Math.max(this.y,e.y),this.z=Math.max(this.z,e.z),this}clamp(e,t){return this.x=Qe(this.x,e.x,t.x),this.y=Qe(this.y,e.y,t.y),this.z=Qe(this.z,e.z,t.z),this}clampScalar(e,t){return this.x=Qe(this.x,e,t),this.y=Qe(this.y,e,t),this.z=Qe(this.z,e,t),this}clampLength(e,t){let n=this.length();return this.divideScalar(n||1).multiplyScalar(Qe(n,e,t))}floor(){return this.x=Math.floor(this.x),this.y=Math.floor(this.y),this.z=Math.floor(this.z),this}ceil(){return this.x=Math.ceil(this.x),this.y=Math.ceil(this.y),this.z=Math.ceil(this.z),this}round(){return this.x=Math.round(this.x),this.y=Math.round(this.y),this.z=Math.round(this.z),this}roundToZero(){return this.x=Math.trunc(this.x),this.y=Math.trunc(this.y),this.z=Math.trunc(this.z),this}negate(){return this.x=-this.x,this.y=-this.y,this.z=-this.z,this}dot(e){return this.x*e.x+this.y*e.y+this.z*e.z}lengthSq(){return this.x*this.x+this.y*this.y+this.z*this.z}length(){return Math.sqrt(this.x*this.x+this.y*this.y+this.z*this.z)}manhattanLength(){return Math.abs(this.x)+Math.abs(this.y)+Math.abs(this.z)}normalize(){return this.divideScalar(this.length()||1)}setLength(e){return this.normalize().multiplyScalar(e)}lerp(e,t){return this.x+=(e.x-this.x)*t,this.y+=(e.y-this.y)*t,this.z+=(e.z-this.z)*t,this}lerpVectors(e,t,n){return this.x=e.x+(t.x-e.x)*n,this.y=e.y+(t.y-e.y)*n,this.z=e.z+(t.z-e.z)*n,this}cross(e){return this.crossVectors(this,e)}crossVectors(e,t){let n=e.x,s=e.y,r=e.z,a=t.x,o=t.y,l=t.z;return this.x=s*l-r*o,this.y=r*a-n*l,this.z=n*o-s*a,this}projectOnVector(e){let t=e.lengthSq();if(t===0)return this.set(0,0,0);let n=e.dot(this)/t;return this.copy(e).multiplyScalar(n)}projectOnPlane(e){return vc.copy(this).projectOnVector(e),this.sub(vc)}reflect(e){return this.sub(vc.copy(e).multiplyScalar(2*this.dot(e)))}angleTo(e){let t=Math.sqrt(this.lengthSq()*e.lengthSq());if(t===0)return Math.PI/2;let n=this.dot(e)/t;return Math.acos(Qe(n,-1,1))}distanceTo(e){return Math.sqrt(this.distanceToSquared(e))}distanceToSquared(e){let t=this.x-e.x,n=this.y-e.y,s=this.z-e.z;return t*t+n*n+s*s}manhattanDistanceTo(e){return Math.abs(this.x-e.x)+Math.abs(this.y-e.y)+Math.abs(this.z-e.z)}setFromSpherical(e){return this.setFromSphericalCoords(e.radius,e.phi,e.theta)}setFromSphericalCoords(e,t,n){let s=Math.sin(t)*e;return this.x=s*Math.sin(n),this.y=Math.cos(t)*e,this.z=s*Math.cos(n),this}setFromCylindrical(e){return this.setFromCylindricalCoords(e.radius,e.theta,e.y)}setFromCylindricalCoords(e,t,n){return this.x=e*Math.sin(t),this.y=n,this.z=e*Math.cos(t),this}setFromMatrixPosition(e){let t=e.elements;return this.x=t[12],this.y=t[13],this.z=t[14],this}setFromMatrixScale(e){let t=this.setFromMatrixColumn(e,0).length(),n=this.setFromMatrixColumn(e,1).length(),s=this.setFromMatrixColumn(e,2).length();return this.x=t,this.y=n,this.z=s,this}setFromMatrixColumn(e,t){return this.fromArray(e.elements,t*4)}setFromMatrix3Column(e,t){return this.fromArray(e.elements,t*3)}setFromEuler(e){return this.x=e._x,this.y=e._y,this.z=e._z,this}setFromColor(e){return this.x=e.r,this.y=e.g,this.z=e.b,this}equals(e){return e.x===this.x&&e.y===this.y&&e.z===this.z}fromArray(e,t=0){return this.x=e[t],this.y=e[t+1],this.z=e[t+2],this}toArray(e=[],t=0){return e[t]=this.x,e[t+1]=this.y,e[t+2]=this.z,e}fromBufferAttribute(e,t){return this.x=e.getX(t),this.y=e.getY(t),this.z=e.getZ(t),this}random(){return this.x=Math.random(),this.y=Math.random(),this.z=Math.random(),this}randomDirection(){let e=Math.random()*Math.PI*2,t=Math.random()*2-1,n=Math.sqrt(1-t*t);return this.x=n*Math.cos(e),this.y=t,this.z=n*Math.sin(e),this}*[Symbol.iterator](){yield this.x,yield this.y,yield this.z}};Uu.prototype.isVector3=!0;var P=Uu,vc=new P,Uh=new $t,Ou=class Ou{constructor(e,t,n,s,r,a,o,l,c){this.elements=[1,0,0,0,1,0,0,0,1],e!==void 0&&this.set(e,t,n,s,r,a,o,l,c)}set(e,t,n,s,r,a,o,l,c){let u=this.elements;return u[0]=e,u[1]=s,u[2]=o,u[3]=t,u[4]=r,u[5]=l,u[6]=n,u[7]=a,u[8]=c,this}identity(){return this.set(1,0,0,0,1,0,0,0,1),this}copy(e){let t=this.elements,n=e.elements;return t[0]=n[0],t[1]=n[1],t[2]=n[2],t[3]=n[3],t[4]=n[4],t[5]=n[5],t[6]=n[6],t[7]=n[7],t[8]=n[8],this}extractBasis(e,t,n){return e.setFromMatrix3Column(this,0),t.setFromMatrix3Column(this,1),n.setFromMatrix3Column(this,2),this}setFromMatrix4(e){let t=e.elements;return this.set(t[0],t[4],t[8],t[1],t[5],t[9],t[2],t[6],t[10]),this}multiply(e){return this.multiplyMatrices(this,e)}premultiply(e){return this.multiplyMatrices(e,this)}multiplyMatrices(e,t){let n=e.elements,s=t.elements,r=this.elements,a=n[0],o=n[3],l=n[6],c=n[1],u=n[4],h=n[7],d=n[2],f=n[5],g=n[8],y=s[0],m=s[3],p=s[6],x=s[1],T=s[4],M=s[7],w=s[2],S=s[5],v=s[8];return r[0]=a*y+o*x+l*w,r[3]=a*m+o*T+l*S,r[6]=a*p+o*M+l*v,r[1]=c*y+u*x+h*w,r[4]=c*m+u*T+h*S,r[7]=c*p+u*M+h*v,r[2]=d*y+f*x+g*w,r[5]=d*m+f*T+g*S,r[8]=d*p+f*M+g*v,this}multiplyScalar(e){let t=this.elements;return t[0]*=e,t[3]*=e,t[6]*=e,t[1]*=e,t[4]*=e,t[7]*=e,t[2]*=e,t[5]*=e,t[8]*=e,this}determinant(){let e=this.elements,t=e[0],n=e[1],s=e[2],r=e[3],a=e[4],o=e[5],l=e[6],c=e[7],u=e[8];return t*a*u-t*o*c-n*r*u+n*o*l+s*r*c-s*a*l}invert(){let e=this.elements,t=e[0],n=e[1],s=e[2],r=e[3],a=e[4],o=e[5],l=e[6],c=e[7],u=e[8],h=u*a-o*c,d=o*l-u*r,f=c*r-a*l,g=t*h+n*d+s*f;if(g===0)return this.set(0,0,0,0,0,0,0,0,0);let y=1/g;return e[0]=h*y,e[1]=(s*c-u*n)*y,e[2]=(o*n-s*a)*y,e[3]=d*y,e[4]=(u*t-s*l)*y,e[5]=(s*r-o*t)*y,e[6]=f*y,e[7]=(n*l-c*t)*y,e[8]=(a*t-n*r)*y,this}transpose(){let e,t=this.elements;return e=t[1],t[1]=t[3],t[3]=e,e=t[2],t[2]=t[6],t[6]=e,e=t[5],t[5]=t[7],t[7]=e,this}getNormalMatrix(e){return this.setFromMatrix4(e).invert().transpose()}transposeIntoArray(e){let t=this.elements;return e[0]=t[0],e[1]=t[3],e[2]=t[6],e[3]=t[1],e[4]=t[4],e[5]=t[7],e[6]=t[2],e[7]=t[5],e[8]=t[8],this}setUvTransform(e,t,n,s,r,a,o){let l=Math.cos(r),c=Math.sin(r);return this.set(n*l,n*c,-n*(l*a+c*o)+a+e,-s*c,s*l,-s*(-c*a+l*o)+o+t,0,0,1),this}scale(e,t){return Gn("Matrix3: .scale() is deprecated. Use .makeScale() instead."),this.premultiply(xc.makeScale(e,t)),this}rotate(e){return Gn("Matrix3: .rotate() is deprecated. Use .makeRotation() instead."),this.premultiply(xc.makeRotation(-e)),this}translate(e,t){return Gn("Matrix3: .translate() is deprecated. Use .makeTranslation() instead."),this.premultiply(xc.makeTranslation(e,t)),this}makeTranslation(e,t){return e.isVector2?this.set(1,0,e.x,0,1,e.y,0,0,1):this.set(1,0,e,0,1,t,0,0,1),this}makeRotation(e){let t=Math.cos(e),n=Math.sin(e);return this.set(t,-n,0,n,t,0,0,0,1),this}makeScale(e,t){return this.set(e,0,0,0,t,0,0,0,1),this}equals(e){let t=this.elements,n=e.elements;for(let s=0;s<9;s++)if(t[s]!==n[s])return!1;return!0}fromArray(e,t=0){for(let n=0;n<9;n++)this.elements[n]=e[n+t];return this}toArray(e=[],t=0){let n=this.elements;return e[t]=n[0],e[t+1]=n[1],e[t+2]=n[2],e[t+3]=n[3],e[t+4]=n[4],e[t+5]=n[5],e[t+6]=n[6],e[t+7]=n[7],e[t+8]=n[8],e}clone(){return new this.constructor().fromArray(this.elements)}};Ou.prototype.isMatrix3=!0;var Xe=Ou,xc=new Xe,Oh=new Xe().set(.4123908,.3575843,.1804808,.212639,.7151687,.0721923,.0193308,.1191948,.9505322),Fh=new Xe().set(3.2409699,-1.5373832,-.4986108,-.9692436,1.8759675,.0415551,.0556301,-.203977,1.0569715);function Rp(){let i={enabled:!0,workingColorSpace:Rr,spaces:{},convert:function(s,r,a){return this.enabled===!1||r===a||!r||!a||(this.spaces[r].transfer===ht&&(s.r=ui(s.r),s.g=ui(s.g),s.b=ui(s.b)),this.spaces[r].primaries!==this.spaces[a].primaries&&(s.applyMatrix3(this.spaces[r].toXYZ),s.applyMatrix3(this.spaces[a].fromXYZ)),this.spaces[a].transfer===ht&&(s.r=Ls(s.r),s.g=Ls(s.g),s.b=Ls(s.b))),s},workingToColorSpace:function(s,r){return this.convert(s,this.workingColorSpace,r)},colorSpaceToWorking:function(s,r){return this.convert(s,r,this.workingColorSpace)},getPrimaries:function(s){return this.spaces[s].primaries},getTransfer:function(s){return s===mi?Cr:this.spaces[s].transfer},getToneMappingMode:function(s){return this.spaces[s].outputColorSpaceConfig.toneMappingMode||"standard"},getLuminanceCoefficients:function(s,r=this.workingColorSpace){return s.fromArray(this.spaces[r].luminanceCoefficients)},define:function(s){Object.assign(this.spaces,s)},_getMatrix:function(s,r,a){return s.copy(this.spaces[a].fromXYZ).multiply(this.spaces[r].toXYZ)},_getDrawingBufferColorSpace:function(s){return this.spaces[s].outputColorSpaceConfig.drawingBufferColorSpace},_getUnpackColorSpace:function(s=this.workingColorSpace){return this.spaces[s].workingColorSpaceConfig.unpackColorSpace}},e=[.64,.33,.3,.6,.15,.06],t=[.2126,.7152,.0722],n=[.3127,.329];return i.define({[Rr]:{primaries:e,whitePoint:n,transfer:Cr,toXYZ:Oh,fromXYZ:Fh,luminanceCoefficients:t,workingColorSpaceConfig:{unpackColorSpace:Yt},outputColorSpaceConfig:{drawingBufferColorSpace:Yt}},[Yt]:{primaries:e,whitePoint:n,transfer:ht,toXYZ:Oh,fromXYZ:Fh,luminanceCoefficients:t,outputColorSpaceConfig:{drawingBufferColorSpace:Yt}}}),i}var at=Rp();function ui(i){return i<.04045?i*.0773993808:Math.pow(i*.9478672986+.0521327014,2.4)}function Ls(i){return i<.0031308?i*12.92:1.055*Math.pow(i,.41666)-.055}var gs,Co=class{static getDataURL(e,t="image/png"){if(/^data:/i.test(e.src)||typeof HTMLCanvasElement>"u")return e.src;let n;if(e instanceof HTMLCanvasElement)n=e;else{gs===void 0&&(gs=Pr("canvas")),gs.width=e.width,gs.height=e.height;let s=gs.getContext("2d");e instanceof ImageData?s.putImageData(e,0,0):s.drawImage(e,0,0,e.width,e.height),n=gs}return n.toDataURL(t)}static sRGBToLinear(e){if(typeof HTMLImageElement<"u"&&e instanceof HTMLImageElement||typeof HTMLCanvasElement<"u"&&e instanceof HTMLCanvasElement||typeof ImageBitmap<"u"&&e instanceof ImageBitmap){let t=Pr("canvas");t.width=e.width,t.height=e.height;let n=t.getContext("2d");n.drawImage(e,0,0,e.width,e.height);let s=n.getImageData(0,0,e.width,e.height),r=s.data;for(let a=0;a<r.length;a++)r[a]=ui(r[a]/255)*255;return n.putImageData(s,0,0),t}else if(e.data){let t=e.data.slice(0);for(let n=0;n<t.length;n++)t instanceof Uint8Array||t instanceof Uint8ClampedArray?t[n]=Math.floor(ui(t[n]/255)*255):t[n]=ui(t[n]);return{data:t,width:e.width,height:e.height}}else return Ge("ImageUtils.sRGBToLinear(): Unsupported image type. No color space conversion applied."),e}},Cp=0,Fs=class{constructor(e=null){this.isTextureSource=!0,Object.defineProperty(this,"id",{value:Cp++}),this.uuid=Oi(),this.data=e,this.dataReady=!0,this.version=0}getSize(e){let t=this.data;return typeof HTMLVideoElement<"u"&&t instanceof HTMLVideoElement?e.set(t.videoWidth,t.videoHeight,0):typeof VideoFrame<"u"&&t instanceof VideoFrame?e.set(t.displayWidth,t.displayHeight,0):t!==null?e.set(t.width||0,t.height||0,t.depth||0):e.set(0,0,0),e}set needsUpdate(e){e===!0&&this.version++}toJSON(e){let t=e===void 0||typeof e=="string";if(!t&&e.images[this.uuid]!==void 0)return e.images[this.uuid];let n={uuid:this.uuid,url:""},s=this.data;if(s!==null){let r;if(Array.isArray(s)){r=[];for(let a=0,o=s.length;a<o;a++)s[a].isDataTexture?r.push(_c(s[a].image)):r.push(_c(s[a]))}else r=_c(s);n.url=r}return t||(e.images[this.uuid]=n),n}};function _c(i){return typeof HTMLImageElement<"u"&&i instanceof HTMLImageElement||typeof HTMLCanvasElement<"u"&&i instanceof HTMLCanvasElement||typeof ImageBitmap<"u"&&i instanceof ImageBitmap?Co.getDataURL(i):i.data?{data:Array.from(i.data),width:i.width,height:i.height,type:i.data.constructor.name}:(Ge("Texture: Unable to serialize Texture."),{})}var Pp=0,bc=new P,tn=class i extends Xn{constructor(e=i.DEFAULT_IMAGE,t=i.DEFAULT_MAPPING,n=Hn,s=Hn,r=en,a=os,o=Dn,l=un,c=i.DEFAULT_ANISOTROPY,u=mi){super(),this.isTexture=!0,Object.defineProperty(this,"id",{value:Pp++}),this.uuid=Oi(),this.name="",this.source=new Fs(e),this.mipmaps=[],this.mapping=t,this.channel=0,this.wrapS=n,this.wrapT=s,this.magFilter=r,this.minFilter=a,this.anisotropy=c,this.format=o,this.internalFormat=null,this.type=l,this.offset=new ne(0,0),this.repeat=new ne(1,1),this.center=new ne(0,0),this.rotation=0,this.matrixAutoUpdate=!0,this.matrix=new Xe,this.generateMipmaps=!0,this.mipmapsAutoUpdate=!0,this.premultiplyAlpha=!1,this.flipY=!0,this.unpackAlignment=4,this.colorSpace=u,this.userData={},this.updateRanges=[],this.version=0,this.onUpdate=null,this.renderTarget=null,this.isRenderTargetTexture=!1,this.isArrayTexture=!!(e&&e.depth&&e.depth>1),this.pmremVersion=0,this.isPMREMTexture=!1,this.normalized=!1}get width(){return this.source.getSize(bc).x}get height(){return this.source.getSize(bc).y}get depth(){return this.source.getSize(bc).z}get image(){return this.source.data}set image(e){this.source.data=e}updateMatrix(){this.matrix.setUvTransform(this.offset.x,this.offset.y,this.repeat.x,this.repeat.y,this.rotation,this.center.x,this.center.y)}addUpdateRange(e,t){this.updateRanges.push({start:e,count:t})}clearUpdateRanges(){this.updateRanges.length=0}clone(){return new this.constructor().copy(this)}copy(e){return this.name=e.name,this.source=e.source,this.mipmaps=e.mipmaps.slice(0),this.mapping=e.mapping,this.channel=e.channel,this.wrapS=e.wrapS,this.wrapT=e.wrapT,this.magFilter=e.magFilter,this.minFilter=e.minFilter,this.anisotropy=e.anisotropy,this.format=e.format,this.internalFormat=e.internalFormat,this.type=e.type,this.normalized=e.normalized,this.offset.copy(e.offset),this.repeat.copy(e.repeat),this.center.copy(e.center),this.rotation=e.rotation,this.matrixAutoUpdate=e.matrixAutoUpdate,this.matrix.copy(e.matrix),this.generateMipmaps=e.generateMipmaps,this.mipmapsAutoUpdate=e.mipmapsAutoUpdate,this.premultiplyAlpha=e.premultiplyAlpha,this.flipY=e.flipY,this.unpackAlignment=e.unpackAlignment,this.colorSpace=e.colorSpace,this.renderTarget=e.renderTarget,this.isRenderTargetTexture=e.isRenderTargetTexture,this.isPMREMTexture=e.isPMREMTexture,this.isArrayTexture=e.isArrayTexture,this.userData=JSON.parse(JSON.stringify(e.userData)),this.needsUpdate=!0,this}setValues(e){for(let t in e){let n=e[t];if(n===void 0){Ge(`Texture.setValues(): parameter '${t}' has value of undefined.`);continue}let s=this[t];if(s===void 0){Ge(`Texture.setValues(): property '${t}' does not exist.`);continue}s&&n&&s.isVector2&&n.isVector2||s&&n&&s.isVector3&&n.isVector3||s&&n&&s.isMatrix3&&n.isMatrix3?s.copy(n):this[t]=n}}toJSON(e){let t=e===void 0||typeof e=="string";if(!t&&e.textures[this.uuid]!==void 0)return e.textures[this.uuid];let n={metadata:{version:4.7,type:"Texture",generator:"Texture.toJSON"},uuid:this.uuid,name:this.name,image:this.source.toJSON(e).uuid,mapping:this.mapping,channel:this.channel,repeat:[this.repeat.x,this.repeat.y],offset:[this.offset.x,this.offset.y],center:[this.center.x,this.center.y],rotation:this.rotation,wrap:[this.wrapS,this.wrapT],format:this.format,internalFormat:this.internalFormat,type:this.type,normalized:this.normalized,colorSpace:this.colorSpace,minFilter:this.minFilter,magFilter:this.magFilter,anisotropy:this.anisotropy,flipY:this.flipY,generateMipmaps:this.generateMipmaps,mipmapsAutoUpdate:this.mipmapsAutoUpdate,premultiplyAlpha:this.premultiplyAlpha,unpackAlignment:this.unpackAlignment};return Object.keys(this.userData).length>0&&(n.userData=this.userData),t||(e.textures[this.uuid]=n),n}dispose(){this.dispatchEvent({type:"dispose"})}transformUv(e){if(this.mapping!==gu)return e;if(e.applyMatrix3(this.matrix),e.x<0||e.x>1)switch(this.wrapS){case Ds:e.x=e.x-Math.floor(e.x);break;case Hn:e.x=e.x<0?0:1;break;case Ao:Math.abs(Math.floor(e.x)%2)===1?e.x=Math.ceil(e.x)-e.x:e.x=e.x-Math.floor(e.x);break}if(e.y<0||e.y>1)switch(this.wrapT){case Ds:e.y=e.y-Math.floor(e.y);break;case Hn:e.y=e.y<0?0:1;break;case Ao:Math.abs(Math.floor(e.y)%2)===1?e.y=Math.ceil(e.y)-e.y:e.y=e.y-Math.floor(e.y);break}return this.flipY&&(e.y=1-e.y),e}set needsUpdate(e){e===!0&&(this.version++,this.source.needsUpdate=!0)}set needsPMREMUpdate(e){e===!0&&this.pmremVersion++}};tn.DEFAULT_IMAGE=null;tn.DEFAULT_MAPPING=gu;tn.DEFAULT_ANISOTROPY=1;var Fu=class Fu{constructor(e=0,t=0,n=0,s=1){this.x=e,this.y=t,this.z=n,this.w=s}get width(){return this.z}set width(e){this.z=e}get height(){return this.w}set height(e){this.w=e}set(e,t,n,s){return this.x=e,this.y=t,this.z=n,this.w=s,this}setScalar(e){return this.x=e,this.y=e,this.z=e,this.w=e,this}setX(e){return this.x=e,this}setY(e){return this.y=e,this}setZ(e){return this.z=e,this}setW(e){return this.w=e,this}setComponent(e,t){switch(e){case 0:this.x=t;break;case 1:this.y=t;break;case 2:this.z=t;break;case 3:this.w=t;break;default:throw new Error("THREE.Vector4: index is out of range: "+e)}return this}getComponent(e){switch(e){case 0:return this.x;case 1:return this.y;case 2:return this.z;case 3:return this.w;default:throw new Error("THREE.Vector4: index is out of range: "+e)}}clone(){return new this.constructor(this.x,this.y,this.z,this.w)}copy(e){return this.x=e.x,this.y=e.y,this.z=e.z,this.w=e.w!==void 0?e.w:1,this}add(e){return this.x+=e.x,this.y+=e.y,this.z+=e.z,this.w+=e.w,this}addScalar(e){return this.x+=e,this.y+=e,this.z+=e,this.w+=e,this}addVectors(e,t){return this.x=e.x+t.x,this.y=e.y+t.y,this.z=e.z+t.z,this.w=e.w+t.w,this}addScaledVector(e,t){return this.x+=e.x*t,this.y+=e.y*t,this.z+=e.z*t,this.w+=e.w*t,this}sub(e){return this.x-=e.x,this.y-=e.y,this.z-=e.z,this.w-=e.w,this}subScalar(e){return this.x-=e,this.y-=e,this.z-=e,this.w-=e,this}subVectors(e,t){return this.x=e.x-t.x,this.y=e.y-t.y,this.z=e.z-t.z,this.w=e.w-t.w,this}multiply(e){return this.x*=e.x,this.y*=e.y,this.z*=e.z,this.w*=e.w,this}multiplyScalar(e){return this.x*=e,this.y*=e,this.z*=e,this.w*=e,this}applyMatrix4(e){let t=this.x,n=this.y,s=this.z,r=this.w,a=e.elements;return this.x=a[0]*t+a[4]*n+a[8]*s+a[12]*r,this.y=a[1]*t+a[5]*n+a[9]*s+a[13]*r,this.z=a[2]*t+a[6]*n+a[10]*s+a[14]*r,this.w=a[3]*t+a[7]*n+a[11]*s+a[15]*r,this}divide(e){return this.x/=e.x,this.y/=e.y,this.z/=e.z,this.w/=e.w,this}divideScalar(e){return this.multiplyScalar(1/e)}setAxisAngleFromQuaternion(e){let t=Qe(e.w,-1,1);this.w=2*Math.acos(t);let n=Math.sqrt(1-t*t);return n<1e-4?(this.x=1,this.y=0,this.z=0):(this.x=e.x/n,this.y=e.y/n,this.z=e.z/n),this}setAxisAngleFromRotationMatrix(e){let t,n,s,r,l=e.elements,c=l[0],u=l[4],h=l[8],d=l[1],f=l[5],g=l[9],y=l[2],m=l[6],p=l[10];if(Math.abs(u-d)<.01&&Math.abs(h-y)<.01&&Math.abs(g-m)<.01){if(Math.abs(u+d)<.1&&Math.abs(h+y)<.1&&Math.abs(g+m)<.1&&Math.abs(c+f+p-3)<.1)return this.set(1,0,0,0),this;t=Math.PI;let T=(c+1)/2,M=(f+1)/2,w=(p+1)/2,S=(u+d)/4,v=(h+y)/4,E=(g+m)/4;return T>M&&T>w?T<.01?(n=0,s=.707106781,r=.707106781):(n=Math.sqrt(T),s=S/n,r=v/n):M>w?M<.01?(n=.707106781,s=0,r=.707106781):(s=Math.sqrt(M),n=S/s,r=E/s):w<.01?(n=.707106781,s=.707106781,r=0):(r=Math.sqrt(w),n=v/r,s=E/r),this.set(n,s,r,t),this}let x=Math.sqrt((m-g)*(m-g)+(h-y)*(h-y)+(d-u)*(d-u));return Math.abs(x)<.001&&(x=1),this.x=(m-g)/x,this.y=(h-y)/x,this.z=(d-u)/x,this.w=Math.acos((c+f+p-1)/2),this}setFromMatrixPosition(e){let t=e.elements;return this.x=t[12],this.y=t[13],this.z=t[14],this.w=t[15],this}min(e){return this.x=Math.min(this.x,e.x),this.y=Math.min(this.y,e.y),this.z=Math.min(this.z,e.z),this.w=Math.min(this.w,e.w),this}max(e){return this.x=Math.max(this.x,e.x),this.y=Math.max(this.y,e.y),this.z=Math.max(this.z,e.z),this.w=Math.max(this.w,e.w),this}clamp(e,t){return this.x=Qe(this.x,e.x,t.x),this.y=Qe(this.y,e.y,t.y),this.z=Qe(this.z,e.z,t.z),this.w=Qe(this.w,e.w,t.w),this}clampScalar(e,t){return this.x=Qe(this.x,e,t),this.y=Qe(this.y,e,t),this.z=Qe(this.z,e,t),this.w=Qe(this.w,e,t),this}clampLength(e,t){let n=this.length();return this.divideScalar(n||1).multiplyScalar(Qe(n,e,t))}floor(){return this.x=Math.floor(this.x),this.y=Math.floor(this.y),this.z=Math.floor(this.z),this.w=Math.floor(this.w),this}ceil(){return this.x=Math.ceil(this.x),this.y=Math.ceil(this.y),this.z=Math.ceil(this.z),this.w=Math.ceil(this.w),this}round(){return this.x=Math.round(this.x),this.y=Math.round(this.y),this.z=Math.round(this.z),this.w=Math.round(this.w),this}roundToZero(){return this.x=Math.trunc(this.x),this.y=Math.trunc(this.y),this.z=Math.trunc(this.z),this.w=Math.trunc(this.w),this}negate(){return this.x=-this.x,this.y=-this.y,this.z=-this.z,this.w=-this.w,this}dot(e){return this.x*e.x+this.y*e.y+this.z*e.z+this.w*e.w}lengthSq(){return this.x*this.x+this.y*this.y+this.z*this.z+this.w*this.w}length(){return Math.sqrt(this.x*this.x+this.y*this.y+this.z*this.z+this.w*this.w)}manhattanLength(){return Math.abs(this.x)+Math.abs(this.y)+Math.abs(this.z)+Math.abs(this.w)}normalize(){return this.divideScalar(this.length()||1)}setLength(e){return this.normalize().multiplyScalar(e)}lerp(e,t){return this.x+=(e.x-this.x)*t,this.y+=(e.y-this.y)*t,this.z+=(e.z-this.z)*t,this.w+=(e.w-this.w)*t,this}lerpVectors(e,t,n){return this.x=e.x+(t.x-e.x)*n,this.y=e.y+(t.y-e.y)*n,this.z=e.z+(t.z-e.z)*n,this.w=e.w+(t.w-e.w)*n,this}equals(e){return e.x===this.x&&e.y===this.y&&e.z===this.z&&e.w===this.w}fromArray(e,t=0){return this.x=e[t],this.y=e[t+1],this.z=e[t+2],this.w=e[t+3],this}toArray(e=[],t=0){return e[t]=this.x,e[t+1]=this.y,e[t+2]=this.z,e[t+3]=this.w,e}fromBufferAttribute(e,t){return this.x=e.getX(t),this.y=e.getY(t),this.z=e.getZ(t),this.w=e.getW(t),this}random(){return this.x=Math.random(),this.y=Math.random(),this.z=Math.random(),this.w=Math.random(),this}*[Symbol.iterator](){yield this.x,yield this.y,yield this.z,yield this.w}};Fu.prototype.isVector4=!0;var xt=Fu,Po=class extends Xn{constructor(e=1,t=1,n={}){super(),n=Object.assign({generateMipmaps:!1,internalFormat:null,minFilter:en,depthBuffer:!0,stencilBuffer:!1,resolveColorBuffer:!0,resolveDepthBuffer:!0,resolveStencilBuffer:!0,storeMultisampledColorBuffer:!0,storeMultisampledDepthBuffer:!0,storeMultisampledStencilBuffer:!0,depthTexture:null,samples:0,count:1,depth:1,multiview:!1,useArrayDepthTexture:!1},n),this.isRenderTarget=!0,this.width=e,this.height=t,this.depth=n.depth,this.scissor=new xt(0,0,e,t),this.scissorTest=!1,this.viewport=new xt(0,0,e,t),this.textures=[];let s=n.count;for(let r=0;r<s;r++)this.textures[r]=new tn({width:e,height:t,depth:n.depth}),this.textures[r].isRenderTargetTexture=!0,this.textures[r].renderTarget=this;this._setTextureOptions(n),this.depthBuffer=n.depthBuffer,this.stencilBuffer=n.stencilBuffer,this.resolveColorBuffer=n.resolveColorBuffer,this.resolveDepthBuffer=n.resolveDepthBuffer,this.resolveStencilBuffer=n.resolveStencilBuffer,this.storeMultisampledColorBuffer=n.storeMultisampledColorBuffer,this.storeMultisampledDepthBuffer=n.storeMultisampledDepthBuffer,this.storeMultisampledStencilBuffer=n.storeMultisampledStencilBuffer,this._depthTexture=null,this.depthTexture=n.depthTexture,this.samples=n.samples,this.multiview=n.multiview,this.useArrayDepthTexture=n.useArrayDepthTexture}_setTextureOptions(e={}){let t={minFilter:en,generateMipmaps:!1,flipY:!1,internalFormat:null};e.mapping!==void 0&&(t.mapping=e.mapping),e.wrapS!==void 0&&(t.wrapS=e.wrapS),e.wrapT!==void 0&&(t.wrapT=e.wrapT),e.wrapR!==void 0&&(t.wrapR=e.wrapR),e.magFilter!==void 0&&(t.magFilter=e.magFilter),e.minFilter!==void 0&&(t.minFilter=e.minFilter),e.format!==void 0&&(t.format=e.format),e.type!==void 0&&(t.type=e.type),e.anisotropy!==void 0&&(t.anisotropy=e.anisotropy),e.colorSpace!==void 0&&(t.colorSpace=e.colorSpace),e.flipY!==void 0&&(t.flipY=e.flipY),e.generateMipmaps!==void 0&&(t.generateMipmaps=e.generateMipmaps),e.mipmapsAutoUpdate!==void 0&&(t.mipmapsAutoUpdate=e.mipmapsAutoUpdate),e.internalFormat!==void 0&&(t.internalFormat=e.internalFormat);for(let n=0;n<this.textures.length;n++)this.textures[n].setValues(t)}get texture(){return this.textures[0]}set texture(e){this.textures[0]=e}set depthTexture(e){this._depthTexture!==null&&this._depthTexture.renderTarget===this&&(this._depthTexture.renderTarget=null),e!==null&&e.renderTarget===null&&(e.renderTarget=this),this._depthTexture=e}get depthTexture(){return this._depthTexture}setSize(e,t,n=1){if(this.width!==e||this.height!==t||this.depth!==n){this.width=e,this.height=t,this.depth=n;for(let r=0,a=this.textures.length;r<a;r++){let o=this.textures[r],l=o.images?o.images[0]:o.image;l.width=e,l.height=t,l.depth=n,o.isData3DTexture!==!0&&(o.isArrayTexture=l.depth>1)}let s=this._depthTexture;this.textures.length===0&&s!==null&&s.renderTarget===this&&(s.image.width=e,s.image.height=t,s.image.depth=n),this.dispose()}this.viewport.set(0,0,e,t),this.scissor.set(0,0,e,t)}clone(){return new this.constructor().copy(this)}copy(e){this.width=e.width,this.height=e.height,this.depth=e.depth,this.scissor.copy(e.scissor),this.scissorTest=e.scissorTest,this.viewport.copy(e.viewport),this.textures.length=0;for(let t=0,n=e.textures.length;t<n;t++){this.textures[t]=e.textures[t].clone(),this.textures[t].isRenderTargetTexture=!0,this.textures[t].renderTarget=this;let s=Object.assign({},e.textures[t].image);this.textures[t].source=new Fs(s)}if(this.depthBuffer=e.depthBuffer,this.stencilBuffer=e.stencilBuffer,this.resolveColorBuffer=e.resolveColorBuffer,this.resolveDepthBuffer=e.resolveDepthBuffer,this.resolveStencilBuffer=e.resolveStencilBuffer,this.storeMultisampledColorBuffer=e.storeMultisampledColorBuffer,this.storeMultisampledDepthBuffer=e.storeMultisampledDepthBuffer,this.storeMultisampledStencilBuffer=e.storeMultisampledStencilBuffer,e.depthTexture!==null)if(e.depthTexture.renderTarget===e){let t=e.depthTexture.clone();t.renderTarget=null,this.depthTexture=t}else this.depthTexture=e.depthTexture;else this.depthTexture=null;return this.samples=e.samples,this.multiview=e.multiview,this.useArrayDepthTexture=e.useArrayDepthTexture,this}dispose(){this.dispatchEvent({type:"dispose"})}},pn=class extends Po{constructor(e=1,t=1,n={}){super(e,t,n),this.isWebGLRenderTarget=!0}},Lr=class extends tn{constructor(e=null,t=1,n=1,s=1){super(null),this.isDataArrayTexture=!0,this.image={data:e,width:t,height:n,depth:s},this.magFilter=wt,this.minFilter=wt,this.wrapR=Hn,this.generateMipmaps=!1,this.flipY=!1,this.unpackAlignment=1,this.layerUpdates=new Set}copy(e){return super.copy(e),this.wrapR=e.wrapR,this}addLayerUpdate(e){this.layerUpdates.add(e)}clearLayerUpdates(){this.layerUpdates.clear()}};var Io=class extends tn{constructor(e=null,t=1,n=1,s=1){super(null),this.isData3DTexture=!0,this.image={data:e,width:t,height:n,depth:s},this.magFilter=wt,this.minFilter=wt,this.wrapR=Hn,this.generateMipmaps=!1,this.flipY=!1,this.unpackAlignment=1}copy(e){return super.copy(e),this.wrapR=e.wrapR,this}};var tl=class tl{constructor(e,t,n,s,r,a,o,l,c,u,h,d,f,g,y,m){this.elements=[1,0,0,0,0,1,0,0,0,0,1,0,0,0,0,1],e!==void 0&&this.set(e,t,n,s,r,a,o,l,c,u,h,d,f,g,y,m)}set(e,t,n,s,r,a,o,l,c,u,h,d,f,g,y,m){let p=this.elements;return p[0]=e,p[4]=t,p[8]=n,p[12]=s,p[1]=r,p[5]=a,p[9]=o,p[13]=l,p[2]=c,p[6]=u,p[10]=h,p[14]=d,p[3]=f,p[7]=g,p[11]=y,p[15]=m,this}identity(){return this.set(1,0,0,0,0,1,0,0,0,0,1,0,0,0,0,1),this}clone(){return new tl().fromArray(this.elements)}copy(e){let t=this.elements,n=e.elements;return t[0]=n[0],t[1]=n[1],t[2]=n[2],t[3]=n[3],t[4]=n[4],t[5]=n[5],t[6]=n[6],t[7]=n[7],t[8]=n[8],t[9]=n[9],t[10]=n[10],t[11]=n[11],t[12]=n[12],t[13]=n[13],t[14]=n[14],t[15]=n[15],this}copyPosition(e){let t=this.elements,n=e.elements;return t[12]=n[12],t[13]=n[13],t[14]=n[14],this}setFromMatrix3(e){let t=e.elements;return this.set(t[0],t[3],t[6],0,t[1],t[4],t[7],0,t[2],t[5],t[8],0,0,0,0,1),this}extractBasis(e,t,n){return this.determinantAffine()===0?(e.set(1,0,0),t.set(0,1,0),n.set(0,0,1),this):(e.setFromMatrixColumn(this,0),t.setFromMatrixColumn(this,1),n.setFromMatrixColumn(this,2),this)}makeBasis(e,t,n){return this.set(e.x,t.x,n.x,0,e.y,t.y,n.y,0,e.z,t.z,n.z,0,0,0,0,1),this}extractRotation(e){if(e.determinantAffine()===0)return this.identity();let t=this.elements,n=e.elements,s=1/ys.setFromMatrixColumn(e,0).length(),r=1/ys.setFromMatrixColumn(e,1).length(),a=1/ys.setFromMatrixColumn(e,2).length();return t[0]=n[0]*s,t[1]=n[1]*s,t[2]=n[2]*s,t[3]=0,t[4]=n[4]*r,t[5]=n[5]*r,t[6]=n[6]*r,t[7]=0,t[8]=n[8]*a,t[9]=n[9]*a,t[10]=n[10]*a,t[11]=0,t[12]=0,t[13]=0,t[14]=0,t[15]=1,this}makeRotationFromEuler(e){let t=this.elements,n=e.x,s=e.y,r=e.z,a=Math.cos(n),o=Math.sin(n),l=Math.cos(s),c=Math.sin(s),u=Math.cos(r),h=Math.sin(r);if(e.order==="XYZ"){let d=a*u,f=a*h,g=o*u,y=o*h;t[0]=l*u,t[4]=-l*h,t[8]=c,t[1]=f+g*c,t[5]=d-y*c,t[9]=-o*l,t[2]=y-d*c,t[6]=g+f*c,t[10]=a*l}else if(e.order==="YXZ"){let d=l*u,f=l*h,g=c*u,y=c*h;t[0]=d+y*o,t[4]=g*o-f,t[8]=a*c,t[1]=a*h,t[5]=a*u,t[9]=-o,t[2]=f*o-g,t[6]=y+d*o,t[10]=a*l}else if(e.order==="ZXY"){let d=l*u,f=l*h,g=c*u,y=c*h;t[0]=d-y*o,t[4]=-a*h,t[8]=g+f*o,t[1]=f+g*o,t[5]=a*u,t[9]=y-d*o,t[2]=-a*c,t[6]=o,t[10]=a*l}else if(e.order==="ZYX"){let d=a*u,f=a*h,g=o*u,y=o*h;t[0]=l*u,t[4]=g*c-f,t[8]=d*c+y,t[1]=l*h,t[5]=y*c+d,t[9]=f*c-g,t[2]=-c,t[6]=o*l,t[10]=a*l}else if(e.order==="YZX"){let d=a*l,f=a*c,g=o*l,y=o*c;t[0]=l*u,t[4]=y-d*h,t[8]=g*h+f,t[1]=h,t[5]=a*u,t[9]=-o*u,t[2]=-c*u,t[6]=f*h+g,t[10]=d-y*h}else if(e.order==="XZY"){let d=a*l,f=a*c,g=o*l,y=o*c;t[0]=l*u,t[4]=-h,t[8]=c*u,t[1]=d*h+y,t[5]=a*u,t[9]=f*h-g,t[2]=g*h-f,t[6]=o*u,t[10]=y*h+d}return t[3]=0,t[7]=0,t[11]=0,t[12]=0,t[13]=0,t[14]=0,t[15]=1,this}makeRotationFromQuaternion(e){return this.compose(Ip,e,kp)}lookAt(e,t,n){let s=this.elements;return dn.subVectors(e,t),dn.lengthSq()===0&&(dn.z=1),dn.normalize(),Ei.crossVectors(n,dn),Ei.lengthSq()===0&&(Math.abs(n.z)===1?dn.x+=1e-4:dn.z+=1e-4,dn.normalize(),Ei.crossVectors(n,dn)),Ei.normalize(),za.crossVectors(dn,Ei),s[0]=Ei.x,s[4]=za.x,s[8]=dn.x,s[1]=Ei.y,s[5]=za.y,s[9]=dn.y,s[2]=Ei.z,s[6]=za.z,s[10]=dn.z,this}multiply(e){return this.multiplyMatrices(this,e)}premultiply(e){return this.multiplyMatrices(e,this)}multiplyMatrices(e,t){let n=e.elements,s=t.elements,r=this.elements,a=n[0],o=n[4],l=n[8],c=n[12],u=n[1],h=n[5],d=n[9],f=n[13],g=n[2],y=n[6],m=n[10],p=n[14],x=n[3],T=n[7],M=n[11],w=n[15],S=s[0],v=s[4],E=s[8],k=s[12],R=s[1],D=s[5],O=s[9],I=s[13],U=s[2],F=s[6],X=s[10],B=s[14],j=s[3],W=s[7],ee=s[11],oe=s[15];return r[0]=a*S+o*R+l*U+c*j,r[4]=a*v+o*D+l*F+c*W,r[8]=a*E+o*O+l*X+c*ee,r[12]=a*k+o*I+l*B+c*oe,r[1]=u*S+h*R+d*U+f*j,r[5]=u*v+h*D+d*F+f*W,r[9]=u*E+h*O+d*X+f*ee,r[13]=u*k+h*I+d*B+f*oe,r[2]=g*S+y*R+m*U+p*j,r[6]=g*v+y*D+m*F+p*W,r[10]=g*E+y*O+m*X+p*ee,r[14]=g*k+y*I+m*B+p*oe,r[3]=x*S+T*R+M*U+w*j,r[7]=x*v+T*D+M*F+w*W,r[11]=x*E+T*O+M*X+w*ee,r[15]=x*k+T*I+M*B+w*oe,this}multiplyScalar(e){let t=this.elements;return t[0]*=e,t[4]*=e,t[8]*=e,t[12]*=e,t[1]*=e,t[5]*=e,t[9]*=e,t[13]*=e,t[2]*=e,t[6]*=e,t[10]*=e,t[14]*=e,t[3]*=e,t[7]*=e,t[11]*=e,t[15]*=e,this}determinant(){let e=this.elements,t=e[0],n=e[4],s=e[8],r=e[12],a=e[1],o=e[5],l=e[9],c=e[13],u=e[2],h=e[6],d=e[10],f=e[14],g=e[3],y=e[7],m=e[11],p=e[15],x=l*f-c*d,T=o*f-c*h,M=o*d-l*h,w=a*f-c*u,S=a*d-l*u,v=a*h-o*u;return t*(y*x-m*T+p*M)-n*(g*x-m*w+p*S)+s*(g*T-y*w+p*v)-r*(g*M-y*S+m*v)}determinantAffine(){let e=this.elements,t=e[0],n=e[4],s=e[8],r=e[1],a=e[5],o=e[9],l=e[2],c=e[6],u=e[10];return t*(a*u-o*c)-n*(r*u-o*l)+s*(r*c-a*l)}transpose(){let e=this.elements,t;return t=e[1],e[1]=e[4],e[4]=t,t=e[2],e[2]=e[8],e[8]=t,t=e[6],e[6]=e[9],e[9]=t,t=e[3],e[3]=e[12],e[12]=t,t=e[7],e[7]=e[13],e[13]=t,t=e[11],e[11]=e[14],e[14]=t,this}setPosition(e,t,n){let s=this.elements;return e.isVector3?(s[12]=e.x,s[13]=e.y,s[14]=e.z):(s[12]=e,s[13]=t,s[14]=n),this}invert(){let e=this.elements,t=e[0],n=e[1],s=e[2],r=e[3],a=e[4],o=e[5],l=e[6],c=e[7],u=e[8],h=e[9],d=e[10],f=e[11],g=e[12],y=e[13],m=e[14],p=e[15],x=t*o-n*a,T=t*l-s*a,M=t*c-r*a,w=n*l-s*o,S=n*c-r*o,v=s*c-r*l,E=u*y-h*g,k=u*m-d*g,R=u*p-f*g,D=h*m-d*y,O=h*p-f*y,I=d*p-f*m,U=x*I-T*O+M*D+w*R-S*k+v*E;if(U===0)return this.set(0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0);let F=1/U;return e[0]=(o*I-l*O+c*D)*F,e[1]=(s*O-n*I-r*D)*F,e[2]=(y*v-m*S+p*w)*F,e[3]=(d*S-h*v-f*w)*F,e[4]=(l*R-a*I-c*k)*F,e[5]=(t*I-s*R+r*k)*F,e[6]=(m*M-g*v-p*T)*F,e[7]=(u*v-d*M+f*T)*F,e[8]=(a*O-o*R+c*E)*F,e[9]=(n*R-t*O-r*E)*F,e[10]=(g*S-y*M+p*x)*F,e[11]=(h*M-u*S-f*x)*F,e[12]=(o*k-a*D-l*E)*F,e[13]=(t*D-n*k+s*E)*F,e[14]=(y*T-g*w-m*x)*F,e[15]=(u*w-h*T+d*x)*F,this}scale(e){let t=this.elements,n=e.x,s=e.y,r=e.z;return t[0]*=n,t[4]*=s,t[8]*=r,t[1]*=n,t[5]*=s,t[9]*=r,t[2]*=n,t[6]*=s,t[10]*=r,t[3]*=n,t[7]*=s,t[11]*=r,this}getMaxScaleOnAxis(){let e=this.elements,t=e[0]*e[0]+e[1]*e[1]+e[2]*e[2],n=e[4]*e[4]+e[5]*e[5]+e[6]*e[6],s=e[8]*e[8]+e[9]*e[9]+e[10]*e[10];return Math.sqrt(Math.max(t,n,s))}makeTranslation(e,t,n){return e.isVector3?this.set(1,0,0,e.x,0,1,0,e.y,0,0,1,e.z,0,0,0,1):this.set(1,0,0,e,0,1,0,t,0,0,1,n,0,0,0,1),this}makeRotationX(e){let t=Math.cos(e),n=Math.sin(e);return this.set(1,0,0,0,0,t,-n,0,0,n,t,0,0,0,0,1),this}makeRotationY(e){let t=Math.cos(e),n=Math.sin(e);return this.set(t,0,n,0,0,1,0,0,-n,0,t,0,0,0,0,1),this}makeRotationZ(e){let t=Math.cos(e),n=Math.sin(e);return this.set(t,-n,0,0,n,t,0,0,0,0,1,0,0,0,0,1),this}makeRotationAxis(e,t){let n=Math.cos(t),s=Math.sin(t),r=1-n,a=e.x,o=e.y,l=e.z,c=r*a,u=r*o;return this.set(c*a+n,c*o-s*l,c*l+s*o,0,c*o+s*l,u*o+n,u*l-s*a,0,c*l-s*o,u*l+s*a,r*l*l+n,0,0,0,0,1),this}makeScale(e,t,n){return this.set(e,0,0,0,0,t,0,0,0,0,n,0,0,0,0,1),this}makeShear(e,t,n,s,r,a){return this.set(1,n,r,0,e,1,a,0,t,s,1,0,0,0,0,1),this}compose(e,t,n){let s=this.elements,r=t._x,a=t._y,o=t._z,l=t._w,c=r+r,u=a+a,h=o+o,d=r*c,f=r*u,g=r*h,y=a*u,m=a*h,p=o*h,x=l*c,T=l*u,M=l*h,w=n.x,S=n.y,v=n.z;return s[0]=(1-(y+p))*w,s[1]=(f+M)*w,s[2]=(g-T)*w,s[3]=0,s[4]=(f-M)*S,s[5]=(1-(d+p))*S,s[6]=(m+x)*S,s[7]=0,s[8]=(g+T)*v,s[9]=(m-x)*v,s[10]=(1-(d+y))*v,s[11]=0,s[12]=e.x,s[13]=e.y,s[14]=e.z,s[15]=1,this}decompose(e,t,n){let s=this.elements;e.x=s[12],e.y=s[13],e.z=s[14];let r=this.determinantAffine();if(r===0)return n.set(1,1,1),t.identity(),this;let a=ys.set(s[0],s[1],s[2]).length(),o=ys.set(s[4],s[5],s[6]).length(),l=ys.set(s[8],s[9],s[10]).length();r<0&&(a=-a),Rn.copy(this);let c=1/a,u=1/o,h=1/l;return Rn.elements[0]*=c,Rn.elements[1]*=c,Rn.elements[2]*=c,Rn.elements[4]*=u,Rn.elements[5]*=u,Rn.elements[6]*=u,Rn.elements[8]*=h,Rn.elements[9]*=h,Rn.elements[10]*=h,t.setFromRotationMatrix(Rn),n.x=a,n.y=o,n.z=l,this}makePerspective(e,t,n,s,r,a,o=xn,l=!1){let c=this.elements,u=2*r/(t-e),h=2*r/(n-s),d=(t+e)/(t-e),f=(n+s)/(n-s),g,y;if(l)g=r/(a-r),y=a*r/(a-r);else if(o===xn)g=-(a+r)/(a-r),y=-2*a*r/(a-r);else if(o===Us)g=-a/(a-r),y=-a*r/(a-r);else throw new Error("THREE.Matrix4.makePerspective(): Invalid coordinate system: "+o);return c[0]=u,c[4]=0,c[8]=d,c[12]=0,c[1]=0,c[5]=h,c[9]=f,c[13]=0,c[2]=0,c[6]=0,c[10]=g,c[14]=y,c[3]=0,c[7]=0,c[11]=-1,c[15]=0,this}makeOrthographic(e,t,n,s,r,a,o=xn,l=!1){let c=this.elements,u=2/(t-e),h=2/(n-s),d=-(t+e)/(t-e),f=-(n+s)/(n-s),g,y;if(l)g=1/(a-r),y=a/(a-r);else if(o===xn)g=-2/(a-r),y=-(a+r)/(a-r);else if(o===Us)g=-1/(a-r),y=-r/(a-r);else throw new Error("THREE.Matrix4.makeOrthographic(): Invalid coordinate system: "+o);return c[0]=u,c[4]=0,c[8]=0,c[12]=d,c[1]=0,c[5]=h,c[9]=0,c[13]=f,c[2]=0,c[6]=0,c[10]=g,c[14]=y,c[3]=0,c[7]=0,c[11]=0,c[15]=1,this}equals(e){let t=this.elements,n=e.elements;for(let s=0;s<16;s++)if(t[s]!==n[s])return!1;return!0}fromArray(e,t=0){for(let n=0;n<16;n++)this.elements[n]=e[n+t];return this}toArray(e=[],t=0){let n=this.elements;return e[t]=n[0],e[t+1]=n[1],e[t+2]=n[2],e[t+3]=n[3],e[t+4]=n[4],e[t+5]=n[5],e[t+6]=n[6],e[t+7]=n[7],e[t+8]=n[8],e[t+9]=n[9],e[t+10]=n[10],e[t+11]=n[11],e[t+12]=n[12],e[t+13]=n[13],e[t+14]=n[14],e[t+15]=n[15],e}};tl.prototype.isMatrix4=!0;var gt=tl,ys=new P,Rn=new gt,Ip=new P(0,0,0),kp=new P(1,1,1),Ei=new P,za=new P,dn=new P,Bh=new gt,zh=new $t,Kn=class i{constructor(e=0,t=0,n=0,s=i.DEFAULT_ORDER){this.isEuler=!0,this._x=e,this._y=t,this._z=n,this._order=s}get x(){return this._x}set x(e){this._x=e,this._onChangeCallback()}get y(){return this._y}set y(e){this._y=e,this._onChangeCallback()}get z(){return this._z}set z(e){this._z=e,this._onChangeCallback()}get order(){return this._order}set order(e){this._order=e,this._onChangeCallback()}set(e,t,n,s=this._order){return this._x=e,this._y=t,this._z=n,this._order=s,this._onChangeCallback(),this}clone(){return new this.constructor(this._x,this._y,this._z,this._order)}copy(e){return this._x=e._x,this._y=e._y,this._z=e._z,this._order=e._order,this._onChangeCallback(),this}setFromRotationMatrix(e,t=this._order,n=!0){let s=e.elements,r=s[0],a=s[4],o=s[8],l=s[1],c=s[5],u=s[9],h=s[2],d=s[6],f=s[10];switch(t){case"XYZ":this._y=Math.asin(Qe(o,-1,1)),Math.abs(o)<.9999999?(this._x=Math.atan2(-u,f),this._z=Math.atan2(-a,r)):(this._x=Math.atan2(d,c),this._z=0);break;case"YXZ":this._x=Math.asin(-Qe(u,-1,1)),Math.abs(u)<.9999999?(this._y=Math.atan2(o,f),this._z=Math.atan2(l,c)):(this._y=Math.atan2(-h,r),this._z=0);break;case"ZXY":this._x=Math.asin(Qe(d,-1,1)),Math.abs(d)<.9999999?(this._y=Math.atan2(-h,f),this._z=Math.atan2(-a,c)):(this._y=0,this._z=Math.atan2(l,r));break;case"ZYX":this._y=Math.asin(-Qe(h,-1,1)),Math.abs(h)<.9999999?(this._x=Math.atan2(d,f),this._z=Math.atan2(l,r)):(this._x=0,this._z=Math.atan2(-a,c));break;case"YZX":this._z=Math.asin(Qe(l,-1,1)),Math.abs(l)<.9999999?(this._x=Math.atan2(-u,c),this._y=Math.atan2(-h,r)):(this._x=0,this._y=Math.atan2(o,f));break;case"XZY":this._z=Math.asin(-Qe(a,-1,1)),Math.abs(a)<.9999999?(this._x=Math.atan2(d,c),this._y=Math.atan2(o,r)):(this._x=Math.atan2(-u,f),this._y=0);break;default:Ge("Euler: .setFromRotationMatrix() encountered an unknown order: "+t)}return this._order=t,n===!0&&this._onChangeCallback(),this}setFromQuaternion(e,t,n){return Bh.makeRotationFromQuaternion(e),this.setFromRotationMatrix(Bh,t,n)}setFromVector3(e,t=this._order){return this.set(e.x,e.y,e.z,t)}reorder(e){return zh.setFromEuler(this),this.setFromQuaternion(zh,e)}equals(e){return e._x===this._x&&e._y===this._y&&e._z===this._z&&e._order===this._order}fromArray(e){return this._x=e[0],this._y=e[1],this._z=e[2],e[3]!==void 0&&(this._order=e[3]),this._onChangeCallback(),this}toArray(e=[],t=0){return e[t]=this._x,e[t+1]=this._y,e[t+2]=this._z,e[t+3]=this._order,e}_onChange(e){return this._onChangeCallback=e,this}_onChangeCallback(){}*[Symbol.iterator](){yield this._x,yield this._y,yield this._z,yield this._order}};Kn.DEFAULT_ORDER="XYZ";var Bs=class{constructor(){this.mask=1}set(e){this.mask=(1<<e|0)>>>0}enable(e){this.mask|=1<<e|0}enableAll(){this.mask=-1}toggle(e){this.mask^=1<<e|0}disable(e){this.mask&=~(1<<e|0)}disableAll(){this.mask=0}test(e){return(this.mask&e.mask)!==0}isEnabled(e){return(this.mask&(1<<e|0))!==0}},Lp=0,Hh=new P,vs=new $t,ri=new gt,Ha=new P,yr=new P,Np=new P,Dp=new $t,Gh=new P(1,0,0),Vh=new P(0,1,0),Wh=new P(0,0,1),Xh={type:"added"},Up={type:"removed"},xs={type:"childadded",child:null},Mc={type:"childremoved",child:null},Sc=!0,Ec=!0,Zt=class i extends Xn{constructor(){super(),this.isObject3D=!0,Object.defineProperty(this,"id",{value:Lp++}),this.uuid=Oi(),this.name="",this.type="Object3D",this.parent=null,this.children=[],this.up=i.DEFAULT_UP.clone();let e=new P,t=new Kn,n=new $t,s=new P(1,1,1);function r(){n.setFromEuler(t,!1)}function a(){t.setFromQuaternion(n,void 0,!1)}t._onChange(r),n._onChange(a),Object.defineProperties(this,{position:{configurable:!0,enumerable:!0,value:e},rotation:{configurable:!0,enumerable:!0,value:t},quaternion:{configurable:!0,enumerable:!0,value:n},scale:{configurable:!0,enumerable:!0,value:s},modelViewMatrix:{value:new gt},normalMatrix:{value:new Xe}}),this.matrix=new gt,this.matrixWorld=new gt,this.matrixAutoUpdate=Sc,this.matrixWorldAutoUpdate=Ec,this.matrixWorldNeedsUpdate=!1,this.layers=new Bs,this.visible=!0,this.castShadow=!1,this.receiveShadow=!1,this.frustumCulled=!0,this.renderOrder=0,this.animations=[],this.customDepthMaterial=void 0,this.customDistanceMaterial=void 0,this.static=!1,this.userData={},this.pivot=null}onBeforeShadow(){}onAfterShadow(){}onBeforeRender(){}onAfterRender(){}applyMatrix4(e){this.matrixAutoUpdate&&this.updateMatrix(),this.matrix.premultiply(e),this.matrix.decompose(this.position,this.quaternion,this.scale),this.pivot!==null&&this.position.copy(this.pivot).applyMatrix4(this.matrix).sub(this.pivot)}applyQuaternion(e){return this.quaternion.premultiply(e),this}setRotationFromAxisAngle(e,t){this.quaternion.setFromAxisAngle(e,t)}setRotationFromEuler(e){this.quaternion.setFromEuler(e,!0)}setRotationFromMatrix(e){this.quaternion.setFromRotationMatrix(e)}setRotationFromQuaternion(e){this.quaternion.copy(e)}rotateOnAxis(e,t){return vs.setFromAxisAngle(e,t),this.quaternion.multiply(vs),this}rotateOnWorldAxis(e,t){return vs.setFromAxisAngle(e,t),this.quaternion.premultiply(vs),this}rotateX(e){return this.rotateOnAxis(Gh,e)}rotateY(e){return this.rotateOnAxis(Vh,e)}rotateZ(e){return this.rotateOnAxis(Wh,e)}translateOnAxis(e,t){return Hh.copy(e).applyQuaternion(this.quaternion),this.position.add(Hh.multiplyScalar(t)),this}translateX(e){return this.translateOnAxis(Gh,e)}translateY(e){return this.translateOnAxis(Vh,e)}translateZ(e){return this.translateOnAxis(Wh,e)}localToWorld(e){return this.updateWorldMatrix(!0,!1),e.applyMatrix4(this.matrixWorld)}worldToLocal(e){return this.updateWorldMatrix(!0,!1),e.applyMatrix4(ri.copy(this.matrixWorld).invert())}lookAt(e,t,n){e.isVector3?Ha.copy(e):Ha.set(e,t,n);let s=this.parent;this.updateWorldMatrix(!0,!1),yr.setFromMatrixPosition(this.matrixWorld),this.isCamera||this.isLight?ri.lookAt(yr,Ha,this.up):ri.lookAt(Ha,yr,this.up),this.quaternion.setFromRotationMatrix(ri),s&&(ri.extractRotation(s.matrixWorld),vs.setFromRotationMatrix(ri),this.quaternion.premultiply(vs.invert()))}add(e){if(arguments.length>1){for(let t=0;t<arguments.length;t++)this.add(arguments[t]);return this}return e===this?(Fe("Object3D.add: object can't be added as a child of itself.",e),this):(e&&e.isObject3D?(e.removeFromParent(),e.parent=this,this.children.push(e),e.dispatchEvent(Xh),xs.child=e,this.dispatchEvent(xs),xs.child=null):Fe("Object3D.add: object not an instance of THREE.Object3D.",e),this)}remove(e){if(arguments.length>1){for(let n=0;n<arguments.length;n++)this.remove(arguments[n]);return this}let t=this.children.indexOf(e);return t!==-1&&(e.parent=null,this.children.splice(t,1),e.dispatchEvent(Up),Mc.child=e,this.dispatchEvent(Mc),Mc.child=null),this}removeFromParent(){let e=this.parent;return e!==null&&e.remove(this),this}clear(){return this.remove(...this.children)}attach(e){return this.updateWorldMatrix(!0,!1),ri.copy(this.matrixWorld).invert(),e.parent!==null&&(e.parent.updateWorldMatrix(!0,!1),ri.multiply(e.parent.matrixWorld)),e.applyMatrix4(ri),e.removeFromParent(),e.parent=this,this.children.push(e),e.updateWorldMatrix(!1,!0),e.dispatchEvent(Xh),xs.child=e,this.dispatchEvent(xs),xs.child=null,this}getObjectById(e){return this.getObjectByProperty("id",e)}getObjectByName(e){return this.getObjectByProperty("name",e)}getObjectByProperty(e,t){if(this[e]===t)return this;for(let n=0,s=this.children.length;n<s;n++){let a=this.children[n].getObjectByProperty(e,t);if(a!==void 0)return a}}getObjectsByProperty(e,t,n=[]){this[e]===t&&n.push(this);let s=this.children;for(let r=0,a=s.length;r<a;r++)s[r].getObjectsByProperty(e,t,n);return n}getWorldPosition(e){return this.updateWorldMatrix(!0,!1),e.setFromMatrixPosition(this.matrixWorld)}getWorldQuaternion(e){return this.updateWorldMatrix(!0,!1),this.matrixWorld.decompose(yr,e,Np),e}getWorldScale(e){return this.updateWorldMatrix(!0,!1),this.matrixWorld.decompose(yr,Dp,e),e}getWorldDirection(e){this.updateWorldMatrix(!0,!1);let t=this.matrixWorld.elements;return e.set(t[8],t[9],t[10]).normalize()}raycast(){}intersectsFrustum(){return!0}traverse(e){e(this);let t=this.children;for(let n=0,s=t.length;n<s;n++)t[n].traverse(e)}traverseVisible(e){if(this.visible===!1)return;e(this);let t=this.children;for(let n=0,s=t.length;n<s;n++)t[n].traverseVisible(e)}traverseAncestors(e){let t=this.parent;t!==null&&(e(t),t.traverseAncestors(e))}updateMatrix(){this.matrix.compose(this.position,this.quaternion,this.scale);let e=this.pivot;if(e!==null){let t=e.x,n=e.y,s=e.z,r=this.matrix.elements;r[12]+=t-r[0]*t-r[4]*n-r[8]*s,r[13]+=n-r[1]*t-r[5]*n-r[9]*s,r[14]+=s-r[2]*t-r[6]*n-r[10]*s}this.matrixWorldNeedsUpdate=!0}updateMatrixWorld(e){this.matrixAutoUpdate&&this.updateMatrix(),(this.matrixWorldNeedsUpdate||e)&&(this.matrixWorldAutoUpdate===!0&&(this.parent===null?this.matrixWorld.copy(this.matrix):this.matrixWorld.multiplyMatrices(this.parent.matrixWorld,this.matrix)),this.matrixWorldNeedsUpdate=!1,e=!0);let t=this.children;for(let n=0,s=t.length;n<s;n++)t[n].updateMatrixWorld(e)}updateWorldMatrix(e,t,n=!1){let s=this.parent;if(e===!0&&s!==null&&s.updateWorldMatrix(!0,!1)===!0&&(n=!0),this.matrixAutoUpdate&&this.updateMatrix(),(this.matrixWorldNeedsUpdate||n)&&(this.matrixWorldAutoUpdate===!0&&(this.parent===null?this.matrixWorld.copy(this.matrix):this.matrixWorld.multiplyMatrices(this.parent.matrixWorld,this.matrix)),this.matrixWorldNeedsUpdate=!1,n=!0),t===!0){let r=this.children;for(let a=0,o=r.length;a<o;a++)r[a].updateWorldMatrix(!1,!0,n)}return n}toJSON(e){let t=e===void 0||typeof e=="string",n={};t&&(e={geometries:{},materials:{},textures:{},images:{},shapes:{},skeletons:{},animations:{},nodes:{}},n.metadata={version:4.7,type:"Object",generator:"Object3D.toJSON"});let s={};s.uuid=this.uuid,s.type=this.type,s.name=this.name,s.castShadow=this.castShadow,s.receiveShadow=this.receiveShadow,s.visible=this.visible,s.frustumCulled=this.frustumCulled,s.renderOrder=this.renderOrder,s.static=this.static,s.matrixAutoUpdate=this.matrixAutoUpdate,s.matrixWorldAutoUpdate=this.matrixWorldAutoUpdate,Object.keys(this.userData).length>0&&(s.userData=this.userData),s.layers=this.layers.mask,s.matrix=this.matrix.toArray(),s.up=this.up.toArray(),this.pivot!==null&&(s.pivot=this.pivot.toArray()),this.morphTargetDictionary!==void 0&&(s.morphTargetDictionary=Object.assign({},this.morphTargetDictionary)),this.morphTargetInfluences!==void 0&&(s.morphTargetInfluences=this.morphTargetInfluences.slice()),this.isMesh&&(s.count=this.count),this.isInstancedMesh&&(s.type="InstancedMesh",s.instanceMatrix=this.instanceMatrix.toJSON(),this.instanceColor!==null&&(s.instanceColor=this.instanceColor.toJSON()),this.morphTexture!==null&&(s.morphTexture=this.morphTexture.toJSON(e))),this.isBatchedMesh&&(s.type="BatchedMesh",s.perObjectFrustumCulled=this.perObjectFrustumCulled,s.sortObjects=this.sortObjects,s.drawRanges=this._drawRanges,s.reservedRanges=this._reservedRanges,s.geometryInfo=this._geometryInfo.map(o=>({...o,boundingBox:o.boundingBox?o.boundingBox.toJSON():void 0,boundingSphere:o.boundingSphere?o.boundingSphere.toJSON():void 0})),s.instanceInfo=this._instanceInfo.map(o=>({...o})),s.availableInstanceIds=this._availableInstanceIds.slice(),s.availableGeometryIds=this._availableGeometryIds.slice(),s.nextIndexStart=this._nextIndexStart,s.nextVertexStart=this._nextVertexStart,s.geometryCount=this._geometryCount,s.maxInstanceCount=this._maxInstanceCount,s.maxVertexCount=this._maxVertexCount,s.maxIndexCount=this._maxIndexCount,s.geometryInitialized=this._geometryInitialized,s.matricesTexture=this._matricesTexture.toJSON(e),s.indirectTexture=this._indirectTexture.toJSON(e),this._colorsTexture!==null&&(s.colorsTexture=this._colorsTexture.toJSON(e)),this.boundingSphere!==null&&(s.boundingSphere=this.boundingSphere.toJSON()),this.boundingBox!==null&&(s.boundingBox=this.boundingBox.toJSON()));function r(o,l){return o[l.uuid]===void 0&&(o[l.uuid]=l.toJSON(e)),l.uuid}if(this.isScene)this.background&&(this.background.isColor?s.background=this.background.toJSON():this.background.isTexture&&(s.background=this.background.toJSON(e).uuid)),this.environment&&this.environment.isTexture&&this.environment.isRenderTargetTexture!==!0&&(s.environment=this.environment.toJSON(e).uuid);else if(this.isMesh||this.isLine||this.isPoints){s.geometry=r(e.geometries,this.geometry);let o=this.geometry.parameters;if(o!==void 0&&o.shapes!==void 0){let l=o.shapes;if(Array.isArray(l))for(let c=0,u=l.length;c<u;c++){let h=l[c];r(e.shapes,h)}else r(e.shapes,l)}}if(this.isSkinnedMesh&&(s.bindMode=this.bindMode,s.bindMatrix=this.bindMatrix.toArray(),this.skeleton!==void 0&&(r(e.skeletons,this.skeleton),s.skeleton=this.skeleton.uuid)),this.material!==void 0)if(Array.isArray(this.material)){let o=[];for(let l=0,c=this.material.length;l<c;l++)o.push(r(e.materials,this.material[l]));s.material=o}else s.material=r(e.materials,this.material);if(this.children.length>0){s.children=[];for(let o=0;o<this.children.length;o++)s.children.push(this.children[o].toJSON(e).object)}if(this.animations.length>0){s.animations=[];for(let o=0;o<this.animations.length;o++){let l=this.animations[o];s.animations.push(r(e.animations,l))}}if(t){let o=a(e.geometries),l=a(e.materials),c=a(e.textures),u=a(e.images),h=a(e.shapes),d=a(e.skeletons),f=a(e.animations),g=a(e.nodes);o.length>0&&(n.geometries=o),l.length>0&&(n.materials=l),c.length>0&&(n.textures=c),u.length>0&&(n.images=u),h.length>0&&(n.shapes=h),d.length>0&&(n.skeletons=d),f.length>0&&(n.animations=f),g.length>0&&(n.nodes=g)}return n.object=s,n;function a(o){let l=[];for(let c in o){let u=o[c];delete u.metadata,l.push(u)}return l}}clone(e){return new this.constructor().copy(this,e)}copy(e,t=!0){if(this.name=e.name,this.up.copy(e.up),this.position.copy(e.position),this.rotation.order=e.rotation.order,this.quaternion.copy(e.quaternion),this.scale.copy(e.scale),this.pivot=e.pivot!==null?e.pivot.clone():null,this.matrix.copy(e.matrix),this.matrixWorld.copy(e.matrixWorld),this.matrixAutoUpdate=e.matrixAutoUpdate,this.matrixWorldAutoUpdate=e.matrixWorldAutoUpdate,this.matrixWorldNeedsUpdate=e.matrixWorldNeedsUpdate,this.layers.mask=e.layers.mask,this.visible=e.visible,this.castShadow=e.castShadow,this.receiveShadow=e.receiveShadow,this.frustumCulled=e.frustumCulled,this.renderOrder=e.renderOrder,this.static=e.static,this.animations=e.animations.slice(),this.userData=JSON.parse(JSON.stringify(e.userData)),t===!0)for(let n=0;n<e.children.length;n++){let s=e.children[n];this.add(s.clone())}return this}dispose(){this.dispatchEvent({type:"dispose"})}static get DEFAULT_MATRIX_AUTO_UPDATE(){return Gn('Object3D: "DEFAULT_MATRIX_AUTO_UPDATE" has been deprecated. Set "matrixAutoUpdate" per object instead.'),Sc}static set DEFAULT_MATRIX_AUTO_UPDATE(e){Gn('Object3D: "DEFAULT_MATRIX_AUTO_UPDATE" has been deprecated. Set "matrixAutoUpdate" per object instead.'),Sc=e}static get DEFAULT_MATRIX_WORLD_AUTO_UPDATE(){return Gn('Object3D: "DEFAULT_MATRIX_WORLD_AUTO_UPDATE" has been deprecated. Set "matrixWorldAutoUpdate" per object instead.'),Ec}static set DEFAULT_MATRIX_WORLD_AUTO_UPDATE(e){Gn('Object3D: "DEFAULT_MATRIX_WORLD_AUTO_UPDATE" has been deprecated. Set "matrixWorldAutoUpdate" per object instead.'),Ec=e}};Zt.DEFAULT_UP=new P(0,1,0);var Vt=class extends Zt{constructor(){super(),this.isGroup=!0,this.type="Group"}},Op={type:"move"},zs=class{constructor(){this._targetRay=null,this._grip=null,this._hand=null}getHandSpace(){return this._hand===null&&(this._hand=new Vt,this._hand.matrixAutoUpdate=!1,this._hand.visible=!1,this._hand.joints={},this._hand.inputState={pinching:!1}),this._hand}getTargetRaySpace(){return this._targetRay===null&&(this._targetRay=new Vt,this._targetRay.matrixAutoUpdate=!1,this._targetRay.visible=!1,this._targetRay.hasLinearVelocity=!1,this._targetRay.linearVelocity=new P,this._targetRay.hasAngularVelocity=!1,this._targetRay.angularVelocity=new P),this._targetRay}getGripSpace(){return this._grip===null&&(this._grip=new Vt,this._grip.matrixAutoUpdate=!1,this._grip.visible=!1,this._grip.hasLinearVelocity=!1,this._grip.linearVelocity=new P,this._grip.hasAngularVelocity=!1,this._grip.angularVelocity=new P,this._grip.eventsEnabled=!1),this._grip}dispatchEvent(e){return this._targetRay!==null&&this._targetRay.dispatchEvent(e),this._grip!==null&&this._grip.dispatchEvent(e),this._hand!==null&&this._hand.dispatchEvent(e),this}connect(e){if(e&&e.hand){let t=this._hand;if(t)for(let n of e.hand.values())this._getHandJoint(t,n)}return this.dispatchEvent({type:"connected",data:e}),this}disconnect(e){return this.dispatchEvent({type:"disconnected",data:e}),this._targetRay!==null&&(this._targetRay.visible=!1),this._grip!==null&&(this._grip.visible=!1),this._hand!==null&&(this._hand.visible=!1),this}update(e,t,n){let s=null,r=null,a=null,o=this._targetRay,l=this._grip,c=this._hand;if(e&&t.session.visibilityState!=="visible-blurred"){if(c&&e.hand){a=!0;for(let y of e.hand.values()){let m=t.getJointPose(y,n),p=this._getHandJoint(c,y);m!==null&&(p.matrix.fromArray(m.transform.matrix),p.matrix.decompose(p.position,p.quaternion,p.scale),p.matrixWorldNeedsUpdate=!0,p.jointRadius=m.radius),p.visible=m!==null}let u=c.joints["index-finger-tip"],h=c.joints["thumb-tip"],d=u.position.distanceTo(h.position),f=.02,g=.005;c.inputState.pinching&&d>f+g?(c.inputState.pinching=!1,this.dispatchEvent({type:"pinchend",handedness:e.handedness,target:this})):!c.inputState.pinching&&d<=f-g&&(c.inputState.pinching=!0,this.dispatchEvent({type:"pinchstart",handedness:e.handedness,target:this}))}else l!==null&&e.gripSpace&&(r=t.getPose(e.gripSpace,n),r!==null&&(l.matrix.fromArray(r.transform.matrix),l.matrix.decompose(l.position,l.quaternion,l.scale),l.matrixWorldNeedsUpdate=!0,r.linearVelocity?(l.hasLinearVelocity=!0,l.linearVelocity.copy(r.linearVelocity)):l.hasLinearVelocity=!1,r.angularVelocity?(l.hasAngularVelocity=!0,l.angularVelocity.copy(r.angularVelocity)):l.hasAngularVelocity=!1,l.eventsEnabled&&l.dispatchEvent({type:"gripUpdated",data:e,target:this})));o!==null&&(s=t.getPose(e.targetRaySpace,n),s===null&&r!==null&&(s=r),s!==null&&(o.matrix.fromArray(s.transform.matrix),o.matrix.decompose(o.position,o.quaternion,o.scale),o.matrixWorldNeedsUpdate=!0,s.linearVelocity?(o.hasLinearVelocity=!0,o.linearVelocity.copy(s.linearVelocity)):o.hasLinearVelocity=!1,s.angularVelocity?(o.hasAngularVelocity=!0,o.angularVelocity.copy(s.angularVelocity)):o.hasAngularVelocity=!1,this.dispatchEvent(Op)))}return o!==null&&(o.visible=s!==null),l!==null&&(l.visible=r!==null),c!==null&&(c.visible=a!==null),this}_getHandJoint(e,t){if(e.joints[t.jointName]===void 0){let n=new Vt;n.matrixAutoUpdate=!1,n.visible=!1,e.joints[t.jointName]=n,e.add(n)}return e.joints[t.jointName]}},nf={aliceblue:15792383,antiquewhite:16444375,aqua:65535,aquamarine:8388564,azure:15794175,beige:16119260,bisque:16770244,black:0,blanchedalmond:16772045,blue:255,blueviolet:9055202,brown:10824234,burlywood:14596231,cadetblue:6266528,chartreuse:8388352,chocolate:13789470,coral:16744272,cornflowerblue:6591981,cornsilk:16775388,crimson:14423100,cyan:65535,darkblue:139,darkcyan:35723,darkgoldenrod:12092939,darkgray:11119017,darkgreen:25600,darkgrey:11119017,darkkhaki:12433259,darkmagenta:9109643,darkolivegreen:5597999,darkorange:16747520,darkorchid:10040012,darkred:9109504,darksalmon:15308410,darkseagreen:9419919,darkslateblue:4734347,darkslategray:3100495,darkslategrey:3100495,darkturquoise:52945,darkviolet:9699539,deeppink:16716947,deepskyblue:49151,dimgray:6908265,dimgrey:6908265,dodgerblue:2003199,firebrick:11674146,floralwhite:16775920,forestgreen:2263842,fuchsia:16711935,gainsboro:14474460,ghostwhite:16316671,gold:16766720,goldenrod:14329120,gray:8421504,green:32768,greenyellow:11403055,grey:8421504,honeydew:15794160,hotpink:16738740,indianred:13458524,indigo:4915330,ivory:16777200,khaki:15787660,lavender:15132410,lavenderblush:16773365,lawngreen:8190976,lemonchiffon:16775885,lightblue:11393254,lightcoral:15761536,lightcyan:14745599,lightgoldenrodyellow:16448210,lightgray:13882323,lightgreen:9498256,lightgrey:13882323,lightpink:16758465,lightsalmon:16752762,lightseagreen:2142890,lightskyblue:8900346,lightslategray:7833753,lightslategrey:7833753,lightsteelblue:11584734,lightyellow:16777184,lime:65280,limegreen:3329330,linen:16445670,magenta:16711935,maroon:8388608,mediumaquamarine:6737322,mediumblue:205,mediumorchid:12211667,mediumpurple:9662683,mediumseagreen:3978097,mediumslateblue:8087790,mediumspringgreen:64154,mediumturquoise:4772300,mediumvioletred:13047173,midnightblue:1644912,mintcream:16121850,mistyrose:16770273,moccasin:16770229,navajowhite:16768685,navy:128,oldlace:16643558,olive:8421376,olivedrab:7048739,orange:16753920,orangered:16729344,orchid:14315734,palegoldenrod:15657130,palegreen:10025880,paleturquoise:11529966,palevioletred:14381203,papayawhip:16773077,peachpuff:16767673,peru:13468991,pink:16761035,plum:14524637,powderblue:11591910,purple:8388736,rebeccapurple:6697881,red:16711680,rosybrown:12357519,royalblue:4286945,saddlebrown:9127187,salmon:16416882,sandybrown:16032864,seagreen:3050327,seashell:16774638,sienna:10506797,silver:12632256,skyblue:8900331,slateblue:6970061,slategray:7372944,slategrey:7372944,snow:16775930,springgreen:65407,steelblue:4620980,tan:13808780,teal:32896,thistle:14204888,tomato:16737095,turquoise:4251856,violet:15631086,wheat:16113331,white:16777215,whitesmoke:16119285,yellow:16776960,yellowgreen:10145074},Cn={h:0,s:0,l:0},Ki={h:0,s:0,l:0};function Tc(i,e,t){return t<0&&(t+=1),t>1&&(t-=1),t<1/6?i+(e-i)*6*t:t<1/2?e:t<2/3?i+(e-i)*6*(2/3-t):i}var Ze=class{constructor(e,t,n){return this.isColor=!0,this.r=1,this.g=1,this.b=1,this.set(e,t,n)}set(e,t,n){if(t===void 0&&n===void 0){let s=e;s&&s.isColor?this.copy(s):typeof s=="number"?this.setHex(s):typeof s=="string"&&this.setStyle(s)}else this.setRGB(e,t,n);return this}setScalar(e){return this.r=e,this.g=e,this.b=e,this}setHex(e,t=Yt){return e=Math.floor(e),this.r=(e>>16&255)/255,this.g=(e>>8&255)/255,this.b=(e&255)/255,at.colorSpaceToWorking(this,t),this}setRGB(e,t,n,s=at.workingColorSpace){return this.r=e,this.g=t,this.b=n,at.colorSpaceToWorking(this,s),this}setHSL(e,t,n,s=at.workingColorSpace){if(e=Ap(e,1),t=Qe(t,0,1),n=Qe(n,0,1),t===0)this.r=this.g=this.b=n;else{let r=n<=.5?n*(1+t):n+t-n*t,a=2*n-r;this.r=Tc(a,r,e+1/3),this.g=Tc(a,r,e),this.b=Tc(a,r,e-1/3)}return at.colorSpaceToWorking(this,s),this}setStyle(e,t=Yt){function n(r){r!==void 0&&parseFloat(r)<1&&Ge("Color: Alpha component of "+e+" will be ignored.")}let s;if(s=/^(\w+)\(([^\)]*)\)/.exec(e)){let r,a=s[1],o=s[2];switch(a){case"rgb":case"rgba":if(r=/^\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)\s*(?:,\s*(\d+(?:\.\d+)?|\.\d+)\s*)?$/.exec(o))return n(r[4]),this.setRGB(Math.min(255,parseInt(r[1],10))/255,Math.min(255,parseInt(r[2],10))/255,Math.min(255,parseInt(r[3],10))/255,t);if(r=/^\s*(\d+(?:\.\d+)?|\.\d+)\%\s*,\s*(\d+(?:\.\d+)?|\.\d+)\%\s*,\s*(\d+(?:\.\d+)?|\.\d+)\%\s*(?:,\s*(\d+(?:\.\d+)?|\.\d+)\s*)?$/.exec(o))return n(r[4]),this.setRGB(Math.min(100,parseFloat(r[1]))/100,Math.min(100,parseFloat(r[2]))/100,Math.min(100,parseFloat(r[3]))/100,t);break;case"hsl":case"hsla":if(r=/^\s*([+-]?(?:\d+(?:\.\d+)?|\.\d+))\s*,\s*(\d+(?:\.\d+)?|\.\d+)\%\s*,\s*(\d+(?:\.\d+)?|\.\d+)\%\s*(?:,\s*(\d+(?:\.\d+)?|\.\d+)\s*)?$/.exec(o))return n(r[4]),this.setHSL(parseFloat(r[1])/360,parseFloat(r[2])/100,parseFloat(r[3])/100,t);break;default:Ge("Color: Unknown color model "+e)}}else if(s=/^\#([A-Fa-f\d]+)$/.exec(e)){let r=s[1],a=r.length;if(a===3)return this.setRGB(parseInt(r.charAt(0),16)/15,parseInt(r.charAt(1),16)/15,parseInt(r.charAt(2),16)/15,t);if(a===6)return this.setHex(parseInt(r,16),t);Ge("Color: Invalid hex color "+e)}else if(e&&e.length>0)return this.setColorName(e,t);return this}setColorName(e,t=Yt){let n=nf[e.toLowerCase()];return n!==void 0?this.setHex(n,t):Ge("Color: Unknown color "+e),this}clone(){return new this.constructor(this.r,this.g,this.b)}copy(e){return this.r=e.r,this.g=e.g,this.b=e.b,this}copySRGBToLinear(e){return this.r=ui(e.r),this.g=ui(e.g),this.b=ui(e.b),this}copyLinearToSRGB(e){return this.r=Ls(e.r),this.g=Ls(e.g),this.b=Ls(e.b),this}convertSRGBToLinear(){return this.copySRGBToLinear(this),this}convertLinearToSRGB(){return this.copyLinearToSRGB(this),this}getHex(e=Yt){return at.workingToColorSpace(qt.copy(this),e),Math.round(Qe(qt.r*255,0,255))*65536+Math.round(Qe(qt.g*255,0,255))*256+Math.round(Qe(qt.b*255,0,255))}getHexString(e=Yt){return("000000"+this.getHex(e).toString(16)).slice(-6)}getHSL(e,t=at.workingColorSpace){at.workingToColorSpace(qt.copy(this),t);let n=qt.r,s=qt.g,r=qt.b,a=Math.max(n,s,r),o=Math.min(n,s,r),l,c,u=(o+a)/2;if(o===a)l=0,c=0;else{let h=a-o;switch(c=u<=.5?h/(a+o):h/(2-a-o),a){case n:l=(s-r)/h+(s<r?6:0);break;case s:l=(r-n)/h+2;break;case r:l=(n-s)/h+4;break}l/=6}return e.h=l,e.s=c,e.l=u,e}getRGB(e,t=at.workingColorSpace){return at.workingToColorSpace(qt.copy(this),t),e.r=qt.r,e.g=qt.g,e.b=qt.b,e}getStyle(e=Yt){at.workingToColorSpace(qt.copy(this),e);let t=qt.r,n=qt.g,s=qt.b;return e!==Yt?`color(${e} ${t.toFixed(3)} ${n.toFixed(3)} ${s.toFixed(3)})`:`rgb(${Math.round(t*255)},${Math.round(n*255)},${Math.round(s*255)})`}offsetHSL(e,t,n){return this.getHSL(Cn),this.setHSL(Cn.h+e,Cn.s+t,Cn.l+n)}add(e){return this.r+=e.r,this.g+=e.g,this.b+=e.b,this}addColors(e,t){return this.r=e.r+t.r,this.g=e.g+t.g,this.b=e.b+t.b,this}addScalar(e){return this.r+=e,this.g+=e,this.b+=e,this}sub(e){return this.r=Math.max(0,this.r-e.r),this.g=Math.max(0,this.g-e.g),this.b=Math.max(0,this.b-e.b),this}multiply(e){return this.r*=e.r,this.g*=e.g,this.b*=e.b,this}multiplyScalar(e){return this.r*=e,this.g*=e,this.b*=e,this}lerp(e,t){return this.r+=(e.r-this.r)*t,this.g+=(e.g-this.g)*t,this.b+=(e.b-this.b)*t,this}lerpColors(e,t,n){return this.r=e.r+(t.r-e.r)*n,this.g=e.g+(t.g-e.g)*n,this.b=e.b+(t.b-e.b)*n,this}lerpHSL(e,t){this.getHSL(Cn),e.getHSL(Ki),Cn.s===0&&(Cn.h=Ki.h),Ki.s===0&&(Ki.h=Cn.h);let n=yc(Cn.h,Ki.h,t),s=yc(Cn.s,Ki.s,t),r=yc(Cn.l,Ki.l,t);return this.setHSL(n,s,r),this}setFromVector3(e){return this.r=e.x,this.g=e.y,this.b=e.z,this}applyMatrix3(e){let t=this.r,n=this.g,s=this.b,r=e.elements;return this.r=r[0]*t+r[3]*n+r[6]*s,this.g=r[1]*t+r[4]*n+r[7]*s,this.b=r[2]*t+r[5]*n+r[8]*s,this}equals(e){return e.r===this.r&&e.g===this.g&&e.b===this.b}fromArray(e,t=0){return this.r=e[t],this.g=e[t+1],this.b=e[t+2],this}toArray(e=[],t=0){return e[t]=this.r,e[t+1]=this.g,e[t+2]=this.b,e}fromBufferAttribute(e,t){return this.r=e.getX(t),this.g=e.getY(t),this.b=e.getZ(t),this}toJSON(){return this.getHex()}*[Symbol.iterator](){yield this.r,yield this.g,yield this.b}},qt=new Ze;Ze.NAMES=nf;var Ji=class extends Zt{constructor(){super(),this.isScene=!0,this.type="Scene",this.background=null,this.environment=null,this.fog=null,this.backgroundBlurriness=0,this.backgroundIntensity=1,this.backgroundRotation=new Kn,this.environmentIntensity=1,this.environmentRotation=new Kn,this.overrideMaterial=null,typeof __THREE_DEVTOOLS__<"u"&&__THREE_DEVTOOLS__.dispatchEvent(new CustomEvent("observe",{detail:this}))}copy(e,t){return super.copy(e,t),this.background=e.background!==null?e.background.clone():null,this.environment=e.environment!==null?e.environment.clone():null,this.fog=e.fog!==null?e.fog.clone():null,this.backgroundBlurriness=e.backgroundBlurriness,this.backgroundIntensity=e.backgroundIntensity,this.backgroundRotation.copy(e.backgroundRotation),this.environmentIntensity=e.environmentIntensity,this.environmentRotation.copy(e.environmentRotation),this.overrideMaterial=e.overrideMaterial!==null?e.overrideMaterial.clone():null,this.matrixAutoUpdate=e.matrixAutoUpdate,this}toJSON(e){let t=super.toJSON(e);return this.fog!==null&&(t.object.fog=this.fog.toJSON()),t.object.backgroundBlurriness=this.backgroundBlurriness,t.object.backgroundIntensity=this.backgroundIntensity,t.object.backgroundRotation=this.backgroundRotation.toArray(),t.object.environmentIntensity=this.environmentIntensity,t.object.environmentRotation=this.environmentRotation.toArray(),t}},Pn=new P,ai=new P,wc=new P,oi=new P,_s=new P,bs=new P,Kh=new P,Ac=new P,Rc=new P,Cc=new P,Pc=new xt,Ic=new xt,kc=new xt,Hs=class i{constructor(e=new P,t=new P,n=new P){this.a=e,this.b=t,this.c=n}static getNormal(e,t,n,s){s.subVectors(n,t),Pn.subVectors(e,t),s.cross(Pn);let r=s.lengthSq();return r>0?s.multiplyScalar(1/Math.sqrt(r)):s.set(0,0,0)}static getBarycoord(e,t,n,s,r){Pn.subVectors(s,t),ai.subVectors(n,t),wc.subVectors(e,t);let a=Pn.dot(Pn),o=Pn.dot(ai),l=Pn.dot(wc),c=ai.dot(ai),u=ai.dot(wc),h=a*c-o*o;if(h===0)return r.set(0,0,0),null;let d=1/h,f=(c*l-o*u)*d,g=(a*u-o*l)*d;return r.set(1-f-g,g,f)}static containsPoint(e,t,n,s){return this.getBarycoord(e,t,n,s,oi)===null?!1:oi.x>=0&&oi.y>=0&&oi.x+oi.y<=1}static getInterpolation(e,t,n,s,r,a,o,l){return this.getBarycoord(e,t,n,s,oi)===null?(l.x=0,l.y=0,"z"in l&&(l.z=0),"w"in l&&(l.w=0),null):(l.setScalar(0),l.addScaledVector(r,oi.x),l.addScaledVector(a,oi.y),l.addScaledVector(o,oi.z),l)}static getInterpolatedAttribute(e,t,n,s,r,a){return Pc.setScalar(0),Ic.setScalar(0),kc.setScalar(0),Pc.fromBufferAttribute(e,t),Ic.fromBufferAttribute(e,n),kc.fromBufferAttribute(e,s),a.setScalar(0),a.addScaledVector(Pc,r.x),a.addScaledVector(Ic,r.y),a.addScaledVector(kc,r.z),a}static isFrontFacing(e,t,n,s){return Pn.subVectors(n,t),ai.subVectors(e,t),Pn.cross(ai).dot(s)<0}set(e,t,n){return this.a.copy(e),this.b.copy(t),this.c.copy(n),this}setFromPointsAndIndices(e,t,n,s){return this.a.copy(e[t]),this.b.copy(e[n]),this.c.copy(e[s]),this}setFromAttributeAndIndices(e,t,n,s){return this.a.fromBufferAttribute(e,t),this.b.fromBufferAttribute(e,n),this.c.fromBufferAttribute(e,s),this}clone(){return new this.constructor().copy(this)}copy(e){return this.a.copy(e.a),this.b.copy(e.b),this.c.copy(e.c),this}getArea(){return Pn.subVectors(this.c,this.b),ai.subVectors(this.a,this.b),Pn.cross(ai).length()*.5}getMidpoint(e){return e.addVectors(this.a,this.b).add(this.c).multiplyScalar(1/3)}getNormal(e){return i.getNormal(this.a,this.b,this.c,e)}getPlane(e){return e.setFromCoplanarPoints(this.a,this.b,this.c)}getBarycoord(e,t){return i.getBarycoord(e,this.a,this.b,this.c,t)}getInterpolation(e,t,n,s,r){return i.getInterpolation(e,this.a,this.b,this.c,t,n,s,r)}containsPoint(e){return i.containsPoint(e,this.a,this.b,this.c)}isFrontFacing(e){return i.isFrontFacing(this.a,this.b,this.c,e)}intersectsBox(e){return e.intersectsTriangle(this)}closestPointToPoint(e,t){let n=this.a,s=this.b,r=this.c,a,o;_s.subVectors(s,n),bs.subVectors(r,n),Ac.subVectors(e,n);let l=_s.dot(Ac),c=bs.dot(Ac);if(l<=0&&c<=0)return t.copy(n);Rc.subVectors(e,s);let u=_s.dot(Rc),h=bs.dot(Rc);if(u>=0&&h<=u)return t.copy(s);let d=l*h-u*c;if(d<=0&&l>=0&&u<=0&&l-u>0)return a=l/(l-u),t.copy(n).addScaledVector(_s,a);Cc.subVectors(e,r);let f=_s.dot(Cc),g=bs.dot(Cc);if(g>=0&&f<=g)return t.copy(r);let y=f*c-l*g;if(y<=0&&c>=0&&g<=0)return o=c/(c-g),t.copy(n).addScaledVector(bs,o);let m=u*g-f*h;if(m<=0&&h-u>=0&&f-g>=0)return Kh.subVectors(r,s),o=(h-u)/(h-u+(f-g)),t.copy(s).addScaledVector(Kh,o);let p=1/(m+y+d);return a=y*p,o=d*p,t.copy(n).addScaledVector(_s,a).addScaledVector(bs,o)}equals(e){return e.a.equals(this.a)&&e.b.equals(this.b)&&e.c.equals(this.c)}},qn=class{constructor(e=new P(1/0,1/0,1/0),t=new P(-1/0,-1/0,-1/0)){this.isBox3=!0,this.min=e,this.max=t}set(e,t){return this.min.copy(e),this.max.copy(t),this}setFromArray(e){this.makeEmpty();for(let t=0,n=e.length;t<n;t+=3)this.expandByPoint(In.fromArray(e,t));return this}setFromBufferAttribute(e){this.makeEmpty();for(let t=0,n=e.count;t<n;t++)this.expandByPoint(In.fromBufferAttribute(e,t));return this}setFromPoints(e){this.makeEmpty();for(let t=0,n=e.length;t<n;t++)this.expandByPoint(e[t]);return this}setFromCenterAndSize(e,t){let n=In.copy(t).multiplyScalar(.5);return this.min.copy(e).sub(n),this.max.copy(e).add(n),this}setFromObject(e,t=!1){return this.makeEmpty(),this.expandByObject(e,t)}clone(){return new this.constructor().copy(this)}copy(e){return this.min.copy(e.min),this.max.copy(e.max),this}makeEmpty(){return this.min.x=this.min.y=this.min.z=1/0,this.max.x=this.max.y=this.max.z=-1/0,this}isEmpty(){return this.max.x<this.min.x||this.max.y<this.min.y||this.max.z<this.min.z}getCenter(e){return this.isEmpty()?e.set(0,0,0):e.addVectors(this.min,this.max).multiplyScalar(.5)}getSize(e){return this.isEmpty()?e.set(0,0,0):e.subVectors(this.max,this.min)}expandByPoint(e){return this.min.min(e),this.max.max(e),this}expandByVector(e){return this.min.sub(e),this.max.add(e),this}expandByScalar(e){return this.min.addScalar(-e),this.max.addScalar(e),this}expandByObject(e,t=!1){e.updateWorldMatrix(!1,!1);let n=e.geometry;if(n!==void 0){let r=n.getAttribute("position");if(t===!0&&r!==void 0&&e.isInstancedMesh!==!0&&e.isBatchedMesh!==!0)for(let a=0,o=r.count;a<o;a++)e.isMesh===!0?e.getVertexPosition(a,In):In.fromBufferAttribute(r,a),In.applyMatrix4(e.matrixWorld),this.expandByPoint(In);else e.boundingBox!==void 0?(e.boundingBox===null&&e.computeBoundingBox(),Ga.copy(e.boundingBox)):(n.boundingBox===null&&n.computeBoundingBox(),Ga.copy(n.boundingBox)),Ga.applyMatrix4(e.matrixWorld),this.union(Ga)}let s=e.children;for(let r=0,a=s.length;r<a;r++)this.expandByObject(s[r],t);return this}containsPoint(e){return e.x>=this.min.x&&e.x<=this.max.x&&e.y>=this.min.y&&e.y<=this.max.y&&e.z>=this.min.z&&e.z<=this.max.z}containsBox(e){return this.min.x<=e.min.x&&e.max.x<=this.max.x&&this.min.y<=e.min.y&&e.max.y<=this.max.y&&this.min.z<=e.min.z&&e.max.z<=this.max.z}getParameter(e,t){return t.set((e.x-this.min.x)/(this.max.x-this.min.x),(e.y-this.min.y)/(this.max.y-this.min.y),(e.z-this.min.z)/(this.max.z-this.min.z))}intersectsBox(e){return e.max.x>=this.min.x&&e.min.x<=this.max.x&&e.max.y>=this.min.y&&e.min.y<=this.max.y&&e.max.z>=this.min.z&&e.min.z<=this.max.z}intersectsSphere(e){return e.isEmpty()?!1:(this.clampPoint(e.center,In),In.distanceToSquared(e.center)<=e.radius*e.radius)}intersectsPlane(e){let t,n;return e.normal.x>0?(t=e.normal.x*this.min.x,n=e.normal.x*this.max.x):(t=e.normal.x*this.max.x,n=e.normal.x*this.min.x),e.normal.y>0?(t+=e.normal.y*this.min.y,n+=e.normal.y*this.max.y):(t+=e.normal.y*this.max.y,n+=e.normal.y*this.min.y),e.normal.z>0?(t+=e.normal.z*this.min.z,n+=e.normal.z*this.max.z):(t+=e.normal.z*this.max.z,n+=e.normal.z*this.min.z),t<=-e.constant&&n>=-e.constant}intersectsTriangle(e){if(this.isEmpty()||(this.getCenter(vr),Va.subVectors(this.max,vr),Ms.subVectors(e.a,vr),Ss.subVectors(e.b,vr),Es.subVectors(e.c,vr),!Lc(Fp,Ms,Ss,Es,Va)))return!1;Ti.subVectors(Ss,Ms),wi.subVectors(Es,Ss),qi.subVectors(Ms,Es);let t=[0,-Ti.z,Ti.y,0,-wi.z,wi.y,0,-qi.z,qi.y,Ti.z,0,-Ti.x,wi.z,0,-wi.x,qi.z,0,-qi.x,-Ti.y,Ti.x,0,-wi.y,wi.x,0,-qi.y,qi.x,0];return Lc(t,Ms,Ss,Es,Va)?(Wa.crossVectors(Ti,wi),t=[Wa.x,Wa.y,Wa.z],Lc(t,Ms,Ss,Es,Va)):!1}clampPoint(e,t){return t.copy(e).clamp(this.min,this.max)}distanceToPoint(e){return this.clampPoint(e,In).distanceTo(e)}getBoundingSphere(e){return this.isEmpty()?e.makeEmpty():(this.getCenter(e.center),e.radius=this.getSize(In).length()*.5),e}intersect(e){return this.min.max(e.min),this.max.min(e.max),this.isEmpty()&&this.makeEmpty(),this}union(e){return this.min.min(e.min),this.max.max(e.max),this}applyMatrix4(e){return this.isEmpty()?this:(li[0].set(this.min.x,this.min.y,this.min.z).applyMatrix4(e),li[1].set(this.min.x,this.min.y,this.max.z).applyMatrix4(e),li[2].set(this.min.x,this.max.y,this.min.z).applyMatrix4(e),li[3].set(this.min.x,this.max.y,this.max.z).applyMatrix4(e),li[4].set(this.max.x,this.min.y,this.min.z).applyMatrix4(e),li[5].set(this.max.x,this.min.y,this.max.z).applyMatrix4(e),li[6].set(this.max.x,this.max.y,this.min.z).applyMatrix4(e),li[7].set(this.max.x,this.max.y,this.max.z).applyMatrix4(e),this.setFromPoints(li),this)}translate(e){return this.min.add(e),this.max.add(e),this}equals(e){return e.min.equals(this.min)&&e.max.equals(this.max)}toJSON(){return{min:this.min.toArray(),max:this.max.toArray()}}fromJSON(e){return this.min.fromArray(e.min),this.max.fromArray(e.max),this}},li=[new P,new P,new P,new P,new P,new P,new P,new P],In=new P,Ga=new qn,Ms=new P,Ss=new P,Es=new P,Ti=new P,wi=new P,qi=new P,vr=new P,Va=new P,Wa=new P,Yi=new P,Fp=[1,0,0,0,1,0,0,0,1];function Lc(i,e,t,n,s){for(let r=0,a=i.length-3;r<=a;r+=3){Yi.fromArray(i,r);let o=s.x*Math.abs(Yi.x)+s.y*Math.abs(Yi.y)+s.z*Math.abs(Yi.z),l=e.dot(Yi),c=t.dot(Yi),u=n.dot(Yi);if(Math.max(-Math.max(l,c,u),Math.min(l,c,u))>o)return!1}return!0}var Lt=new P,Xa=new ne,Bp=0,kn=class extends Xn{constructor(e,t,n=!1){if(super(),Array.isArray(e))throw new TypeError("THREE.BufferAttribute: array should be a Typed Array.");this.isBufferAttribute=!0,Object.defineProperty(this,"id",{value:Bp++}),this.name="",this.array=e,this.itemSize=t,this.count=e!==void 0?e.length/t:0,this.normalized=n,this.usage=Ru,this.updateRanges=[],this.gpuType=bn,this.version=0,this._normalizationScale=e!==void 0?Hl(e):void 0}onUploadCallback(){}set needsUpdate(e){e===!0&&this.version++}setUsage(e){return this.usage=e,this}addUpdateRange(e,t){this.updateRanges.push({start:e,count:t})}clearUpdateRanges(){this.updateRanges.length=0}copy(e){return this.name=e.name,this.array=new e.array.constructor(e.array),this.itemSize=e.itemSize,this.count=e.count,this.normalized=e.normalized,this.usage=e.usage,this.gpuType=e.gpuType,this._normalizationScale=e._normalizationScale,this}copyAt(e,t,n){e*=this.itemSize,n*=t.itemSize;for(let s=0,r=this.itemSize;s<r;s++)this.array[e+s]=t.array[n+s];return this}copyArray(e){return this.array.set(e),this}applyMatrix3(e){if(this.itemSize===2)for(let t=0,n=this.count;t<n;t++)Xa.fromBufferAttribute(this,t),Xa.applyMatrix3(e),this.setXY(t,Xa.x,Xa.y);else if(this.itemSize===3)for(let t=0,n=this.count;t<n;t++)Lt.fromBufferAttribute(this,t),Lt.applyMatrix3(e),this.setXYZ(t,Lt.x,Lt.y,Lt.z);return this}applyMatrix4(e){for(let t=0,n=this.count;t<n;t++)Lt.fromBufferAttribute(this,t),Lt.applyMatrix4(e),this.setXYZ(t,Lt.x,Lt.y,Lt.z);return this}applyNormalMatrix(e){for(let t=0,n=this.count;t<n;t++)Lt.fromBufferAttribute(this,t),Lt.applyNormalMatrix(e),this.setXYZ(t,Lt.x,Lt.y,Lt.z);return this}transformDirection(e){for(let t=0,n=this.count;t<n;t++)Lt.fromBufferAttribute(this,t),Lt.transformDirection(e),this.setXYZ(t,Lt.x,Lt.y,Lt.z);return this}set(e,t=0){return this.array.set(e,t),this}getComponent(e,t){let n=this.array[e*this.itemSize+t];return this.normalized&&(n=this._denormalize(n)),n}setComponent(e,t,n){return this.normalized&&(n=this._normalize(n)),this.array[e*this.itemSize+t]=n,this}getX(e){let t=this.array[e*this.itemSize];return this.normalized&&(t=this._denormalize(t)),t}setX(e,t){return this.normalized&&(t=this._normalize(t)),this.array[e*this.itemSize]=t,this}getY(e){let t=this.array[e*this.itemSize+1];return this.normalized&&(t=this._denormalize(t)),t}setY(e,t){return this.normalized&&(t=this._normalize(t)),this.array[e*this.itemSize+1]=t,this}getZ(e){let t=this.array[e*this.itemSize+2];return this.normalized&&(t=this._denormalize(t)),t}setZ(e,t){return this.normalized&&(t=this._normalize(t)),this.array[e*this.itemSize+2]=t,this}getW(e){let t=this.array[e*this.itemSize+3];return this.normalized&&(t=this._denormalize(t)),t}setW(e,t){return this.normalized&&(t=this._normalize(t)),this.array[e*this.itemSize+3]=t,this}setXY(e,t,n){return e*=this.itemSize,this.normalized&&(t=this._normalize(t),n=this._normalize(n)),this.array[e+0]=t,this.array[e+1]=n,this}setXYZ(e,t,n,s){return e*=this.itemSize,this.normalized&&(t=this._normalize(t),n=this._normalize(n),s=this._normalize(s)),this.array[e+0]=t,this.array[e+1]=n,this.array[e+2]=s,this}setXYZW(e,t,n,s,r){return e*=this.itemSize,this.normalized&&(t=this._normalize(t),n=this._normalize(n),s=this._normalize(s),r=this._normalize(r)),this.array[e+0]=t,this.array[e+1]=n,this.array[e+2]=s,this.array[e+3]=r,this}onUpload(e){return this.onUploadCallback=e,this}clone(){return new this.constructor(this.array,this.itemSize).copy(this)}toJSON(){let e={itemSize:this.itemSize,type:this.array.constructor.name,array:Array.from(this.array),normalized:this.normalized};return e.name=this.name,e.usage=this.usage,e.gpuType=this.gpuType,e}dispose(){this.dispatchEvent({type:"dispose"})}_denormalize(e){let t=this._normalizationScale;return t!==void 0?Math.max(e/t,-1):ef(e,this.array)}_normalize(e){let t=this._normalizationScale;return t!==void 0?Math.round(e*t):tf(e,this.array)}};var Nr=class extends kn{constructor(e,t,n){super(new Uint16Array(e),t,n)}};var Dr=class extends kn{constructor(e,t,n){super(new Uint32Array(e),t,n)}};var et=class extends kn{constructor(e,t,n){super(new Float32Array(e),t,n)}},zp=new qn,xr=new P,Nc=new P,Ri=class{constructor(e=new P,t=-1){this.isSphere=!0,this.center=e,this.radius=t}set(e,t){return this.center.copy(e),this.radius=t,this}setFromPoints(e,t){let n=this.center;t!==void 0?n.copy(t):zp.setFromPoints(e).getCenter(n);let s=0;for(let r=0,a=e.length;r<a;r++)s=Math.max(s,n.distanceToSquared(e[r]));return this.radius=Math.sqrt(s),this}copy(e){return this.center.copy(e.center),this.radius=e.radius,this}isEmpty(){return this.radius<0}makeEmpty(){return this.center.set(0,0,0),this.radius=-1,this}containsPoint(e){return this.radius>=0&&e.distanceToSquared(this.center)<=this.radius*this.radius}distanceToPoint(e){return e.distanceTo(this.center)-this.radius}intersectsSphere(e){if(this.isEmpty()||e.isEmpty())return!1;let t=this.radius+e.radius;return e.center.distanceToSquared(this.center)<=t*t}intersectsBox(e){return e.intersectsSphere(this)}intersectsPlane(e){return Math.abs(e.distanceToPoint(this.center))<=this.radius}clampPoint(e,t){let n=this.center.distanceToSquared(e);return t.copy(e),n>this.radius*this.radius&&(t.sub(this.center).normalize(),t.multiplyScalar(this.radius).add(this.center)),t}getBoundingBox(e){return this.isEmpty()?(e.makeEmpty(),e):(e.set(this.center,this.center),e.expandByScalar(this.radius),e)}applyMatrix4(e){return this.center.applyMatrix4(e),this.radius=this.radius*e.getMaxScaleOnAxis(),this}translate(e){return this.center.add(e),this}expandByPoint(e){if(this.isEmpty())return this.center.copy(e),this.radius=0,this;xr.subVectors(e,this.center);let t=xr.lengthSq();if(t>this.radius*this.radius){let n=Math.sqrt(t),s=(n-this.radius)*.5;this.center.addScaledVector(xr,s/n),this.radius+=s}return this}union(e){return e.isEmpty()?this:this.isEmpty()?(this.copy(e),this):(this.center.equals(e.center)===!0?this.radius=Math.max(this.radius,e.radius):(Nc.subVectors(e.center,this.center).setLength(e.radius),this.expandByPoint(xr.copy(e.center).add(Nc)),this.expandByPoint(xr.copy(e.center).sub(Nc))),this)}equals(e){return e.center.equals(this.center)&&e.radius===this.radius}clone(){return new this.constructor().copy(this)}toJSON(){return{radius:this.radius,center:this.center.toArray()}}fromJSON(e){return this.radius=e.radius,this.center.fromArray(e.center),this}},Hp=0,vn=new gt,Dc=new Zt,Ts=new P,fn=new qn,_r=new qn,Bn=new P,Ka=new P,qa=new P,Nt=class i extends Xn{constructor(){super(),this.isBufferGeometry=!0,Object.defineProperty(this,"id",{value:Hp++}),this.uuid=Oi(),this.name="",this.type="BufferGeometry",this.index=null,this.indirect=null,this.indirectOffset=0,this.attributes={},this.morphAttributes={},this.morphTargetsRelative=!1,this.groups=[],this.boundingBox=null,this.boundingSphere=null,this.drawRange={start:0,count:1/0},this.userData={},this._transformed=!1}getIndex(){return this.index}setIndex(e){return Array.isArray(e)?this.index=new(Ep(e)?Dr:Nr)(e,1):this.index=e,this}setIndirect(e,t=0){return this.indirect=e,this.indirectOffset=t,this}getIndirect(){return this.indirect}getAttribute(e){return this.attributes[e]}setAttribute(e,t){return this.attributes[e]=t,this}deleteAttribute(e){return delete this.attributes[e],this}hasAttribute(e){return this.attributes[e]!==void 0}addGroup(e,t,n=0){this.groups.push({start:e,count:t,materialIndex:n})}clearGroups(){this.groups=[]}setDrawRange(e,t){this.drawRange.start=e,this.drawRange.count=t}applyMatrix4(e){let t=this.attributes.position;t!==void 0&&(t.applyMatrix4(e),t.needsUpdate=!0);let n=this.attributes.normal;if(n!==void 0){let r=new Xe().getNormalMatrix(e);n.applyNormalMatrix(r),n.needsUpdate=!0}let s=this.attributes.tangent;return s!==void 0&&(s.transformDirection(e),s.needsUpdate=!0),this.boundingBox!==null&&this.computeBoundingBox(),this.boundingSphere!==null&&this.computeBoundingSphere(),this._transformed=!0,this}applyQuaternion(e){return vn.makeRotationFromQuaternion(e),this.applyMatrix4(vn),this}rotateX(e){return vn.makeRotationX(e),this.applyMatrix4(vn),this}rotateY(e){return vn.makeRotationY(e),this.applyMatrix4(vn),this}rotateZ(e){return vn.makeRotationZ(e),this.applyMatrix4(vn),this}translate(e,t,n){return vn.makeTranslation(e,t,n),this.applyMatrix4(vn),this}scale(e,t,n){return vn.makeScale(e,t,n),this.applyMatrix4(vn),this}lookAt(e){return Dc.lookAt(e),Dc.updateMatrix(),this.applyMatrix4(Dc.matrix),this}center(){return this.computeBoundingBox(),this.boundingBox.getCenter(Ts).negate(),this.translate(Ts.x,Ts.y,Ts.z),this}setFromPoints(e){let t=this.getAttribute("position");if(t===void 0){let n=[];for(let s=0,r=e.length;s<r;s++){let a=e[s];n.push(a.x,a.y,a.z||0)}this.setAttribute("position",new et(n,3))}else{let n=Math.min(e.length,t.count);for(let s=0;s<n;s++){let r=e[s];t.setXYZ(s,r.x,r.y,r.z||0)}e.length>t.count&&Ge("BufferGeometry: Buffer size too small for points data. Use .dispose() and create a new geometry."),t.needsUpdate=!0}return this}computeBoundingBox(){this.boundingBox===null&&(this.boundingBox=new qn);let e=this.attributes.position,t=this.morphAttributes.position;if(e&&e.isGLBufferAttribute){Fe("BufferGeometry.computeBoundingBox(): GLBufferAttribute requires a manual bounding box.",this),this.boundingBox.set(new P(-1/0,-1/0,-1/0),new P(1/0,1/0,1/0));return}if(e!==void 0){if(this.boundingBox.setFromBufferAttribute(e),t)for(let n=0,s=t.length;n<s;n++){let r=t[n];fn.setFromBufferAttribute(r),this.morphTargetsRelative?(Ka.addVectors(this.boundingBox.min,fn.min),qa.addVectors(this.boundingBox.max,fn.max),this.boundingBox.expandByPoint(Ka),this.boundingBox.expandByPoint(qa)):(this.boundingBox.expandByPoint(fn.min),this.boundingBox.expandByPoint(fn.max))}}else this.boundingBox.makeEmpty();(isNaN(this.boundingBox.min.x)||isNaN(this.boundingBox.min.y)||isNaN(this.boundingBox.min.z))&&Fe('BufferGeometry.computeBoundingBox(): Computed min/max have NaN values. The "position" attribute is likely to have NaN values.',this)}computeBoundingSphere(){this.boundingSphere===null&&(this.boundingSphere=new Ri);let e=this.attributes.position,t=this.morphAttributes.position;if(e&&e.isGLBufferAttribute){Fe("BufferGeometry.computeBoundingSphere(): GLBufferAttribute requires a manual bounding sphere.",this),this.boundingSphere.set(new P,1/0);return}if(e){let n=this.boundingSphere.center;if(fn.setFromBufferAttribute(e),t)for(let r=0,a=t.length;r<a;r++){let o=t[r];_r.setFromBufferAttribute(o),this.morphTargetsRelative?(Ka.addVectors(fn.min,_r.min),qa.addVectors(fn.max,_r.max),fn.expandByPoint(Ka),fn.expandByPoint(qa)):(fn.expandByPoint(_r.min),fn.expandByPoint(_r.max))}fn.getCenter(n);let s=0;for(let r=0,a=e.count;r<a;r++)Bn.fromBufferAttribute(e,r),s=Math.max(s,n.distanceToSquared(Bn));if(t)for(let r=0,a=t.length;r<a;r++){let o=t[r],l=this.morphTargetsRelative;for(let c=0,u=o.count;c<u;c++)Bn.fromBufferAttribute(o,c),l&&(Ts.fromBufferAttribute(e,c),Bn.add(Ts)),s=Math.max(s,n.distanceToSquared(Bn))}this.boundingSphere.radius=Math.sqrt(s),isNaN(this.boundingSphere.radius)&&Fe('BufferGeometry.computeBoundingSphere(): Computed radius is NaN. The "position" attribute is likely to have NaN values.',this)}}computeTangents(){let e=this.index,t=this.attributes;if(e===null||t.position===void 0||t.normal===void 0||t.uv===void 0){Fe("BufferGeometry: .computeTangents() failed. Missing required attributes (index, position, normal or uv)");return}let n=t.position,s=t.normal,r=t.uv,a=this.getAttribute("tangent");(a===void 0||a.count!==n.count)&&(a=new kn(new Float32Array(4*n.count),4),this.setAttribute("tangent",a));let o=[],l=[],c=new Uint8Array(n.count);for(let k=0;k<n.count;k++)o[k]=new P,l[k]=new P;let u=new P,h=new P,d=new P,f=new ne,g=new ne,y=new ne,m=new P,p=new P;function x(k,R,D){c[k]=c[R]=c[D]=1,u.fromBufferAttribute(n,k),h.fromBufferAttribute(n,R),d.fromBufferAttribute(n,D),f.fromBufferAttribute(r,k),g.fromBufferAttribute(r,R),y.fromBufferAttribute(r,D),h.sub(u),d.sub(u),g.sub(f),y.sub(f);let O=1/(g.x*y.y-y.x*g.y);isFinite(O)&&(m.copy(h).multiplyScalar(y.y).addScaledVector(d,-g.y).multiplyScalar(O),p.copy(d).multiplyScalar(g.x).addScaledVector(h,-y.x).multiplyScalar(O),o[k].add(m),o[R].add(m),o[D].add(m),l[k].add(p),l[R].add(p),l[D].add(p))}let T=this.groups;T.length===0&&(T=[{start:0,count:e.count}]);for(let k=0,R=T.length;k<R;++k){let D=T[k],O=D.start,I=D.count;for(let U=O,F=Math.min(e.count,O+I);U<F;U+=3)x(e.getX(U+0),e.getX(U+1),e.getX(U+2))}let M=new P,w=new P,S=new P,v=new P;function E(k){S.fromBufferAttribute(s,k),v.copy(S);let R=o[k];M.copy(R),M.sub(S.multiplyScalar(S.dot(R))).normalize(),M.lengthSq()===0&&(Math.abs(v.x)<.9?M.set(1,0,0):M.set(0,1,0),M.crossVectors(v,M).normalize()),w.crossVectors(v,R);let O=w.dot(l[k])<0?-1:1;a.setXYZW(k,M.x,M.y,M.z,O)}for(let k=0,R=n.count;k<R;++k)c[k]&&E(k);this._transformed=!0}computeVertexNormals(){let e=this.index,t=this.getAttribute("position");if(t!==void 0){let n=this.getAttribute("normal");if(n===void 0||n.count!==t.count)n=new kn(new Float32Array(t.count*3),3),this.setAttribute("normal",n);else for(let d=0,f=n.count;d<f;d++)n.setXYZ(d,0,0,0);let s=new P,r=new P,a=new P,o=new P,l=new P,c=new P,u=new P,h=new P;if(e)for(let d=0,f=e.count;d<f;d+=3){let g=e.getX(d+0),y=e.getX(d+1),m=e.getX(d+2);s.fromBufferAttribute(t,g),r.fromBufferAttribute(t,y),a.fromBufferAttribute(t,m),u.subVectors(a,r),h.subVectors(s,r),u.cross(h),o.fromBufferAttribute(n,g),l.fromBufferAttribute(n,y),c.fromBufferAttribute(n,m),o.add(u),l.add(u),c.add(u),n.setXYZ(g,o.x,o.y,o.z),n.setXYZ(y,l.x,l.y,l.z),n.setXYZ(m,c.x,c.y,c.z)}else for(let d=0,f=t.count;d<f;d+=3)s.fromBufferAttribute(t,d+0),r.fromBufferAttribute(t,d+1),a.fromBufferAttribute(t,d+2),u.subVectors(a,r),h.subVectors(s,r),u.cross(h),n.setXYZ(d+0,u.x,u.y,u.z),n.setXYZ(d+1,u.x,u.y,u.z),n.setXYZ(d+2,u.x,u.y,u.z);this.normalizeNormals(),n.needsUpdate=!0}}normalizeNormals(){let e=this.attributes.normal;for(let t=0,n=e.count;t<n;t++)Bn.fromBufferAttribute(e,t),Bn.normalize(),e.setXYZ(t,Bn.x,Bn.y,Bn.z)}toNonIndexed(){function e(o,l){let c=o.array,u=o.itemSize,h=o.normalized,d=new c.constructor(l.length*u),f=0,g=0;for(let y=0,m=l.length;y<m;y++){o.isInterleavedBufferAttribute?f=l[y]*o.data.stride+o.offset:f=l[y]*u;for(let p=0;p<u;p++)d[g++]=c[f++]}return new kn(d,u,h)}if(this.index===null)return Ge("BufferGeometry.toNonIndexed(): BufferGeometry is already non-indexed."),this;let t=new i,n=this.index.array,s=this.attributes;for(let o in s){let l=s[o],c=e(l,n);t.setAttribute(o,c)}let r=this.morphAttributes;for(let o in r){let l=[],c=r[o];for(let u=0,h=c.length;u<h;u++){let d=c[u],f=e(d,n);l.push(f)}t.morphAttributes[o]=l}t.morphTargetsRelative=this.morphTargetsRelative;let a=this.groups;for(let o=0,l=a.length;o<l;o++){let c=a[o];t.addGroup(c.start,c.count,c.materialIndex)}return t}toJSON(){let e={metadata:{version:4.7,type:"BufferGeometry",generator:"BufferGeometry.toJSON"}};if(e.uuid=this.uuid,e.type=this.parameters!==void 0&&this._transformed===!0?"BufferGeometry":this.type,e.name=this.name,Object.keys(this.userData).length>0&&(e.userData=this.userData),this.parameters!==void 0&&this._transformed!==!0){let l=this.parameters;for(let c in l)l[c]!==void 0&&(e[c]=l[c]);return e}e.data={attributes:{}};let t=this.index;t!==null&&(e.data.index={type:t.array.constructor.name,array:Array.prototype.slice.call(t.array)});let n=this.attributes;for(let l in n){let c=n[l];e.data.attributes[l]=c.toJSON(e.data)}let s={},r=!1;for(let l in this.morphAttributes){let c=this.morphAttributes[l],u=[];for(let h=0,d=c.length;h<d;h++){let f=c[h];u.push(f.toJSON(e.data))}u.length>0&&(s[l]=u,r=!0)}r&&(e.data.morphAttributes=s,e.data.morphTargetsRelative=this.morphTargetsRelative);let a=this.groups;a.length>0&&(e.data.groups=JSON.parse(JSON.stringify(a)));let o=this.boundingSphere;return o!==null&&(e.data.boundingSphere=o.toJSON()),e}clone(){return new this.constructor().copy(this)}copy(e){this.index=null,this.attributes={},this.morphAttributes={},this.groups=[],this.boundingBox=null,this.boundingSphere=null;let t={};this.name=e.name;let n=e.index;n!==null&&this.setIndex(n.clone());let s=e.attributes;for(let c in s){let u=s[c];this.setAttribute(c,u.clone(t))}let r=e.morphAttributes;for(let c in r){let u=[],h=r[c];for(let d=0,f=h.length;d<f;d++)u.push(h[d].clone(t));this.morphAttributes[c]=u}this.morphTargetsRelative=e.morphTargetsRelative;let a=e.groups;for(let c=0,u=a.length;c<u;c++){let h=a[c];this.addGroup(h.start,h.count,h.materialIndex)}let o=e.boundingBox;o!==null&&(this.boundingBox=o.clone());let l=e.boundingSphere;return l!==null&&(this.boundingSphere=l.clone()),this.drawRange.start=e.drawRange.start,this.drawRange.count=e.drawRange.count,this.userData=e.userData,this._transformed=e._transformed,this}dispose(){this.dispatchEvent({type:"dispose"})}},ko=class{constructor(e,t){this.isInterleavedBuffer=!0,this.array=e,this.stride=t,this.count=e!==void 0?e.length/t:0,this.usage=Ru,this.updateRanges=[],this.version=0,this.uuid=Oi()}onUploadCallback(){}set needsUpdate(e){e===!0&&this.version++}setUsage(e){return this.usage=e,this}addUpdateRange(e,t){this.updateRanges.push({start:e,count:t})}clearUpdateRanges(){this.updateRanges.length=0}copy(e){return this.array=new e.array.constructor(e.array),this.count=e.count,this.stride=e.stride,this.usage=e.usage,this}copyAt(e,t,n){e*=this.stride,n*=t.stride;for(let s=0,r=this.stride;s<r;s++)this.array[e+s]=t.array[n+s];return this}set(e,t=0){return this.array.set(e,t),this}clone(e){e.arrayBuffers===void 0&&(e.arrayBuffers={});let t=qh(this.array);e.arrayBuffers[t]===void 0&&(e.arrayBuffers[t]=this.array.slice(0).buffer);let n=new this.array.constructor(e.arrayBuffers[t]),s=new this.constructor(n,this.stride);return s.setUsage(this.usage),s}onUpload(e){return this.onUploadCallback=e,this}toJSON(e){e.arrayBuffers===void 0&&(e.arrayBuffers={});let t=qh(this.array);e.arrayBuffers[t]===void 0&&(e.arrayBuffers[t]=Array.from(new Uint32Array(this.array.slice(0).buffer)));let n={uuid:this.uuid,buffer:t,type:this.array.constructor.name,stride:this.stride};return n.usage=this.usage,n}};function qh(i){return i.buffer._uuid===void 0&&(i.buffer._uuid=Oi()),i.byteOffset===0&&i.byteLength===i.buffer.byteLength?i.buffer._uuid:i.buffer._uuid+":"+i.byteOffset+":"+i.byteLength}var Qt=new P,Ur=class i{constructor(e,t,n,s=!1){this.isInterleavedBufferAttribute=!0,this.name="",this.data=e,this.itemSize=t,this.offset=n,this.normalized=s,this._normalizationScale=e!==void 0?Hl(e.array):void 0}get count(){return this.data.count}get array(){return this.data.array}set needsUpdate(e){this.data.needsUpdate=e}applyMatrix4(e){for(let t=0,n=this.data.count;t<n;t++)Qt.fromBufferAttribute(this,t),Qt.applyMatrix4(e),this.setXYZ(t,Qt.x,Qt.y,Qt.z);return this}applyNormalMatrix(e){for(let t=0,n=this.count;t<n;t++)Qt.fromBufferAttribute(this,t),Qt.applyNormalMatrix(e),this.setXYZ(t,Qt.x,Qt.y,Qt.z);return this}transformDirection(e){for(let t=0,n=this.count;t<n;t++)Qt.fromBufferAttribute(this,t),Qt.transformDirection(e),this.setXYZ(t,Qt.x,Qt.y,Qt.z);return this}getComponent(e,t){let n=this.array[e*this.data.stride+this.offset+t];return this.normalized&&(n=this._denormalize(n)),n}setComponent(e,t,n){return this.normalized&&(n=this._normalize(n)),this.data.array[e*this.data.stride+this.offset+t]=n,this}setX(e,t){return this.normalized&&(t=this._normalize(t)),this.data.array[e*this.data.stride+this.offset]=t,this}setY(e,t){return this.normalized&&(t=this._normalize(t)),this.data.array[e*this.data.stride+this.offset+1]=t,this}setZ(e,t){return this.normalized&&(t=this._normalize(t)),this.data.array[e*this.data.stride+this.offset+2]=t,this}setW(e,t){return this.normalized&&(t=this._normalize(t)),this.data.array[e*this.data.stride+this.offset+3]=t,this}getX(e){let t=this.data.array[e*this.data.stride+this.offset];return this.normalized&&(t=this._denormalize(t)),t}getY(e){let t=this.data.array[e*this.data.stride+this.offset+1];return this.normalized&&(t=this._denormalize(t)),t}getZ(e){let t=this.data.array[e*this.data.stride+this.offset+2];return this.normalized&&(t=this._denormalize(t)),t}getW(e){let t=this.data.array[e*this.data.stride+this.offset+3];return this.normalized&&(t=this._denormalize(t)),t}setXY(e,t,n){return e=e*this.data.stride+this.offset,this.normalized&&(t=this._normalize(t),n=this._normalize(n)),this.data.array[e+0]=t,this.data.array[e+1]=n,this}setXYZ(e,t,n,s){return e=e*this.data.stride+this.offset,this.normalized&&(t=this._normalize(t),n=this._normalize(n),s=this._normalize(s)),this.data.array[e+0]=t,this.data.array[e+1]=n,this.data.array[e+2]=s,this}setXYZW(e,t,n,s,r){return e=e*this.data.stride+this.offset,this.normalized&&(t=this._normalize(t),n=this._normalize(n),s=this._normalize(s),r=this._normalize(r)),this.data.array[e+0]=t,this.data.array[e+1]=n,this.data.array[e+2]=s,this.data.array[e+3]=r,this}clone(e){if(e===void 0){Ir("InterleavedBufferAttribute.clone(): Cloning an interleaved buffer attribute will de-interleave buffer data.");let t=[];for(let n=0;n<this.count;n++){let s=n*this.data.stride+this.offset;for(let r=0;r<this.itemSize;r++)t.push(this.data.array[s+r])}return new kn(new this.array.constructor(t),this.itemSize,this.normalized)}else return e.interleavedBuffers===void 0&&(e.interleavedBuffers={}),e.interleavedBuffers[this.data.uuid]===void 0&&(e.interleavedBuffers[this.data.uuid]=this.data.clone(e)),new i(e.interleavedBuffers[this.data.uuid],this.itemSize,this.offset,this.normalized)}toJSON(e){if(e===void 0){Ir("InterleavedBufferAttribute.toJSON(): Serializing an interleaved buffer attribute will de-interleave buffer data.");let t=[];for(let n=0;n<this.count;n++){let s=n*this.data.stride+this.offset;for(let r=0;r<this.itemSize;r++)t.push(this.data.array[s+r])}return{itemSize:this.itemSize,type:this.array.constructor.name,array:t,normalized:this.normalized}}else return e.interleavedBuffers===void 0&&(e.interleavedBuffers={}),e.interleavedBuffers[this.data.uuid]===void 0&&(e.interleavedBuffers[this.data.uuid]=this.data.toJSON(e)),{isInterleavedBufferAttribute:!0,itemSize:this.itemSize,data:this.data.uuid,offset:this.offset,normalized:this.normalized}}_denormalize(e){let t=this._normalizationScale;return t!==void 0?Math.max(e/t,-1):ef(e,this.data.array)}_normalize(e){let t=this._normalizationScale;return t!==void 0?Math.round(e*t):tf(e,this.data.array)}},Uc=new P,Gp=new P,Vp=new Xe,ln=class{constructor(e=new P(1,0,0),t=0){this.isPlane=!0,this.normal=e,this.constant=t}set(e,t){return this.normal.copy(e),this.constant=t,this}setComponents(e,t,n,s){return this.normal.set(e,t,n),this.constant=s,this}setFromNormalAndCoplanarPoint(e,t){return this.normal.copy(e),this.constant=-t.dot(this.normal),this}setFromCoplanarPoints(e,t,n){let s=Uc.subVectors(n,t).cross(Gp.subVectors(e,t)).normalize();return this.setFromNormalAndCoplanarPoint(s,e),this}copy(e){return this.normal.copy(e.normal),this.constant=e.constant,this}normalize(){let e=1/this.normal.length();return this.normal.multiplyScalar(e),this.constant*=e,this}negate(){return this.constant*=-1,this.normal.negate(),this}distanceToPoint(e){return this.normal.dot(e)+this.constant}distanceToSphere(e){return this.distanceToPoint(e.center)-e.radius}projectPoint(e,t){return t.copy(e).addScaledVector(this.normal,-this.distanceToPoint(e))}intersectLine(e,t,n=!0){let s=e.delta(Uc),r=this.normal.dot(s);if(r===0)return this.distanceToPoint(e.start)===0?t.copy(e.start):null;let a=-(e.start.dot(this.normal)+this.constant)/r;return n===!0&&(a<0||a>1)?null:t.copy(e.start).addScaledVector(s,a)}intersectsLine(e){let t=this.distanceToPoint(e.start),n=this.distanceToPoint(e.end);return t<0&&n>0||n<0&&t>0}intersectsBox(e){return e.intersectsPlane(this)}intersectsSphere(e){return e.intersectsPlane(this)}coplanarPoint(e){return e.copy(this.normal).multiplyScalar(-this.constant)}applyMatrix4(e,t){let n=t||Vp.getNormalMatrix(e),s=this.coplanarPoint(Uc).applyMatrix4(e),r=this.normal.applyMatrix3(n).normalize();return this.constant=-s.dot(r),this}translate(e){return this.constant-=e.dot(this.normal),this}equals(e){return e.normal.equals(this.normal)&&e.constant===this.constant}clone(){return new this.constructor().copy(this)}toJSON(){return{normal:this.normal.toArray(),constant:this.constant}}fromJSON(e){return this.normal.fromArray(e.normal),this.constant=e.constant,this}},Wp=0,Yn=class extends Xn{constructor(){super(),this.isMaterial=!0,Object.defineProperty(this,"id",{value:Wp++}),this.uuid=Oi(),this.name="",this.type="Material",this.blending=Ys,this.side=Ni,this.vertexColors=!1,this.opacity=1,this.transparent=!1,this.alphaHash=!1,this.blendSrc=ou,this.blendDst=lu,this.blendEquation=rs,this.blendSrcAlpha=null,this.blendDstAlpha=null,this.blendEquationAlpha=null,this.blendColor=new Ze(0,0,0),this.blendAlpha=0,this.depthFunc=Ns,this.depthTest=!0,this.depthWrite=!0,this.stencilWriteMask=255,this.stencilFunc=Wd,this.stencilRef=0,this.stencilFuncMask=255,this.stencilFail=xo,this.stencilZFail=xo,this.stencilZPass=xo,this.stencilWrite=!1,this.clippingPlanes=null,this.clipIntersection=!1,this.clipShadows=!1,this.shadowSide=null,this.colorWrite=!0,this.precision=null,this.polygonOffset=!1,this.polygonOffsetFactor=0,this.polygonOffsetUnits=0,this.dithering=!1,this.alphaToCoverage=!1,this.premultipliedAlpha=!1,this.forceSinglePass=!1,this.allowOverride=!0,this.visible=!0,this.toneMapped=!0,this.userData={},this.version=0,this._alphaTest=0}get alphaTest(){return this._alphaTest}set alphaTest(e){this._alphaTest>0!=e>0&&this.version++,this._alphaTest=e}onBeforeRender(){}onBeforeCompile(){}customProgramCacheKey(){return this.onBeforeCompile.toString()}setValues(e){if(e!==void 0)for(let t in e){let n=e[t];if(n===void 0){Ge(`Material: parameter '${t}' has value of undefined.`);continue}let s=this[t];if(s===void 0){Ge(`Material: '${t}' is not a property of THREE.${this.type}.`);continue}s&&s.isColor?s.set(n):s&&s.isVector2&&n&&n.isVector2||s&&s.isEuler&&n&&n.isEuler||s&&s.isVector3&&n&&n.isVector3?s.copy(n):this[t]=n}}toJSON(e){let t=e===void 0||typeof e=="string";t&&(e={textures:{},images:{}});let n={metadata:{version:4.7,type:"Material",generator:"Material.toJSON"}};n.uuid=this.uuid,n.type=this.type,n.blending=this.blending,n.side=this.side,n.shadowSide=this.shadowSide,n.vertexColors=this.vertexColors,n.opacity=this.opacity,n.transparent=this.transparent,n.blendSrc=this.blendSrc,n.blendDst=this.blendDst,n.blendEquation=this.blendEquation,n.blendSrcAlpha=this.blendSrcAlpha,n.blendDstAlpha=this.blendDstAlpha,n.blendEquationAlpha=this.blendEquationAlpha,n.blendColor=this.blendColor.getHex(),n.blendAlpha=this.blendAlpha,n.depthFunc=this.depthFunc,n.depthTest=this.depthTest,n.depthWrite=this.depthWrite,n.colorWrite=this.colorWrite,n.clipIntersection=this.clipIntersection,n.clipShadows=this.clipShadows,n.stencilWriteMask=this.stencilWriteMask,n.stencilFunc=this.stencilFunc,n.stencilRef=this.stencilRef,n.stencilFuncMask=this.stencilFuncMask,n.stencilFail=this.stencilFail,n.stencilZFail=this.stencilZFail,n.stencilZPass=this.stencilZPass,n.stencilWrite=this.stencilWrite,n.polygonOffset=this.polygonOffset,n.polygonOffsetFactor=this.polygonOffsetFactor,n.polygonOffsetUnits=this.polygonOffsetUnits,n.dithering=this.dithering,n.alphaTest=this.alphaTest,n.alphaHash=this.alphaHash,n.alphaToCoverage=this.alphaToCoverage,n.premultipliedAlpha=this.premultipliedAlpha,n.forceSinglePass=this.forceSinglePass,n.allowOverride=this.allowOverride,n.visible=this.visible,n.toneMapped=this.toneMapped,n.name=this.name,this.color&&this.color.isColor&&(n.color=this.color.getHex()),this.roughness!==void 0&&(n.roughness=this.roughness),this.metalness!==void 0&&(n.metalness=this.metalness),this.sheen!==void 0&&(n.sheen=this.sheen),this.sheenColor&&this.sheenColor.isColor&&(n.sheenColor=this.sheenColor.getHex()),this.sheenRoughness!==void 0&&(n.sheenRoughness=this.sheenRoughness),this.emissive&&this.emissive.isColor&&(n.emissive=this.emissive.getHex()),this.emissiveIntensity!==void 0&&(n.emissiveIntensity=this.emissiveIntensity),this.specular&&this.specular.isColor&&(n.specular=this.specular.getHex()),this.specularIntensity!==void 0&&(n.specularIntensity=this.specularIntensity),this.specularColor&&this.specularColor.isColor&&(n.specularColor=this.specularColor.getHex()),this.shininess!==void 0&&(n.shininess=this.shininess),this.clearcoat!==void 0&&(n.clearcoat=this.clearcoat),this.clearcoatRoughness!==void 0&&(n.clearcoatRoughness=this.clearcoatRoughness),this.diffuseRoughness!==void 0&&(n.diffuseRoughness=this.diffuseRoughness),this.diffuseRoughnessMap&&this.diffuseRoughnessMap.isTexture&&(n.diffuseRoughnessMap=this.diffuseRoughnessMap.toJSON(e).uuid),this.clearcoatMap&&this.clearcoatMap.isTexture&&(n.clearcoatMap=this.clearcoatMap.toJSON(e).uuid),this.clearcoatRoughnessMap&&this.clearcoatRoughnessMap.isTexture&&(n.clearcoatRoughnessMap=this.clearcoatRoughnessMap.toJSON(e).uuid),this.clearcoatNormalMap&&this.clearcoatNormalMap.isTexture&&(n.clearcoatNormalMap=this.clearcoatNormalMap.toJSON(e).uuid,n.clearcoatNormalScale=this.clearcoatNormalScale.toArray()),this.sheenColorMap&&this.sheenColorMap.isTexture&&(n.sheenColorMap=this.sheenColorMap.toJSON(e).uuid),this.sheenRoughnessMap&&this.sheenRoughnessMap.isTexture&&(n.sheenRoughnessMap=this.sheenRoughnessMap.toJSON(e).uuid),this.dispersion!==void 0&&(n.dispersion=this.dispersion),this.retroreflectivity!==void 0&&(n.retroreflectivity=this.retroreflectivity),this.iridescence!==void 0&&(n.iridescence=this.iridescence),this.iridescenceIOR!==void 0&&(n.iridescenceIOR=this.iridescenceIOR),this.iridescenceThicknessMinimum!==void 0&&(n.iridescenceThicknessMinimum=this.iridescenceThicknessMinimum),this.iridescenceThicknessMaximum!==void 0&&(n.iridescenceThicknessMaximum=this.iridescenceThicknessMaximum),this.iridescenceMap&&this.iridescenceMap.isTexture&&(n.iridescenceMap=this.iridescenceMap.toJSON(e).uuid),this.iridescenceThicknessMap&&this.iridescenceThicknessMap.isTexture&&(n.iridescenceThicknessMap=this.iridescenceThicknessMap.toJSON(e).uuid),this.anisotropy!==void 0&&(n.anisotropy=this.anisotropy),this.anisotropyRotation!==void 0&&(n.anisotropyRotation=this.anisotropyRotation),this.anisotropyMap&&this.anisotropyMap.isTexture&&(n.anisotropyMap=this.anisotropyMap.toJSON(e).uuid),this.map&&this.map.isTexture&&(n.map=this.map.toJSON(e).uuid),this.matcap&&this.matcap.isTexture&&(n.matcap=this.matcap.toJSON(e).uuid),this.alphaMap&&this.alphaMap.isTexture&&(n.alphaMap=this.alphaMap.toJSON(e).uuid),this.lightMap&&this.lightMap.isTexture&&(n.lightMap=this.lightMap.toJSON(e).uuid,n.lightMapIntensity=this.lightMapIntensity),this.aoMap&&this.aoMap.isTexture&&(n.aoMap=this.aoMap.toJSON(e).uuid,n.aoMapIntensity=this.aoMapIntensity),this.bumpMap&&this.bumpMap.isTexture&&(n.bumpMap=this.bumpMap.toJSON(e).uuid,n.bumpScale=this.bumpScale),this.normalMap&&this.normalMap.isTexture&&(n.normalMap=this.normalMap.toJSON(e).uuid,n.normalMapType=this.normalMapType,n.normalScale=this.normalScale.toArray()),this.displacementMap&&this.displacementMap.isTexture&&(n.displacementMap=this.displacementMap.toJSON(e).uuid,n.displacementScale=this.displacementScale,n.displacementBias=this.displacementBias),this.roughnessMap&&this.roughnessMap.isTexture&&(n.roughnessMap=this.roughnessMap.toJSON(e).uuid),this.metalnessMap&&this.metalnessMap.isTexture&&(n.metalnessMap=this.metalnessMap.toJSON(e).uuid),this.emissiveMap&&this.emissiveMap.isTexture&&(n.emissiveMap=this.emissiveMap.toJSON(e).uuid),this.specularMap&&this.specularMap.isTexture&&(n.specularMap=this.specularMap.toJSON(e).uuid),this.specularIntensityMap&&this.specularIntensityMap.isTexture&&(n.specularIntensityMap=this.specularIntensityMap.toJSON(e).uuid),this.specularColorMap&&this.specularColorMap.isTexture&&(n.specularColorMap=this.specularColorMap.toJSON(e).uuid),this.envMap&&this.envMap.isTexture&&(n.envMap=this.envMap.toJSON(e).uuid,this.combine!==void 0&&(n.combine=this.combine)),this.envMapRotation!==void 0&&(n.envMapRotation=this.envMapRotation.toArray()),this.envMapIntensity!==void 0&&(n.envMapIntensity=this.envMapIntensity),this.reflectivity!==void 0&&(n.reflectivity=this.reflectivity),this.refractionRatio!==void 0&&(n.refractionRatio=this.refractionRatio),this.gradientMap&&this.gradientMap.isTexture&&(n.gradientMap=this.gradientMap.toJSON(e).uuid),this.transmission!==void 0&&(n.transmission=this.transmission),this.transmissionMap&&this.transmissionMap.isTexture&&(n.transmissionMap=this.transmissionMap.toJSON(e).uuid),this.thickness!==void 0&&(n.thickness=this.thickness),this.thicknessMap&&this.thicknessMap.isTexture&&(n.thicknessMap=this.thicknessMap.toJSON(e).uuid),this.attenuationDistance!==void 0&&(n.attenuationDistance=this.attenuationDistance),this.attenuationColor!==void 0&&(n.attenuationColor=this.attenuationColor.getHex()),this.size!==void 0&&(n.size=this.size),this.sizeAttenuation!==void 0&&(n.sizeAttenuation=this.sizeAttenuation),Array.isArray(this.clippingPlanes)&&this.clippingPlanes.length>0&&(n.clippingPlanes=this.clippingPlanes.map(r=>r.toJSON())),this.rotation!==void 0&&(n.rotation=this.rotation),this.depthPacking!==void 0&&(n.depthPacking=this.depthPacking),this.linewidth!==void 0&&(n.linewidth=this.linewidth),this.linecap!==void 0&&(n.linecap=this.linecap),this.linejoin!==void 0&&(n.linejoin=this.linejoin),this.dashSize!==void 0&&(n.dashSize=this.dashSize),this.gapSize!==void 0&&(n.gapSize=this.gapSize),this.scale!==void 0&&(n.scale=this.scale),this.wireframe!==void 0&&(n.wireframe=this.wireframe),this.wireframeLinewidth!==void 0&&(n.wireframeLinewidth=this.wireframeLinewidth),this.wireframeLinecap!==void 0&&(n.wireframeLinecap=this.wireframeLinecap),this.wireframeLinejoin!==void 0&&(n.wireframeLinejoin=this.wireframeLinejoin),this.flatShading!==void 0&&(n.flatShading=this.flatShading),this.fog!==void 0&&(n.fog=this.fog),Object.keys(this.userData).length>0&&(n.userData=this.userData);function s(r){let a=[];for(let o in r){let l=r[o];delete l.metadata,a.push(l)}return a}if(t){let r=s(e.textures),a=s(e.images);r.length>0&&(n.textures=r),a.length>0&&(n.images=a)}return n}fromJSON(e,t){if(e.uuid!==void 0&&(this.uuid=e.uuid),e.name!==void 0&&(this.name=e.name),e.color!==void 0&&this.color!==void 0&&this.color.setHex(e.color),e.roughness!==void 0&&(this.roughness=e.roughness),e.metalness!==void 0&&(this.metalness=e.metalness),e.sheen!==void 0&&(this.sheen=e.sheen),e.sheenColor!==void 0&&(this.sheenColor=new Ze().setHex(e.sheenColor)),e.sheenRoughness!==void 0&&(this.sheenRoughness=e.sheenRoughness),e.emissive!==void 0&&this.emissive!==void 0&&this.emissive.setHex(e.emissive),e.specular!==void 0&&this.specular!==void 0&&this.specular.setHex(e.specular),e.specularIntensity!==void 0&&(this.specularIntensity=e.specularIntensity),e.specularColor!==void 0&&this.specularColor!==void 0&&this.specularColor.setHex(e.specularColor),e.shininess!==void 0&&(this.shininess=e.shininess),e.clearcoat!==void 0&&(this.clearcoat=e.clearcoat),e.clearcoatRoughness!==void 0&&(this.clearcoatRoughness=e.clearcoatRoughness),e.diffuseRoughness!==void 0&&(this.diffuseRoughness=e.diffuseRoughness),e.dispersion!==void 0&&(this.dispersion=e.dispersion),e.retroreflectivity!==void 0&&(this.retroreflectivity=e.retroreflectivity),e.iridescence!==void 0&&(this.iridescence=e.iridescence),e.iridescenceIOR!==void 0&&(this.iridescenceIOR=e.iridescenceIOR),e.iridescenceThicknessMinimum!==void 0&&(this.iridescenceThicknessMinimum=e.iridescenceThicknessMinimum),e.iridescenceThicknessMaximum!==void 0&&(this.iridescenceThicknessMaximum=e.iridescenceThicknessMaximum),e.iridescenceThicknessRange!==void 0&&(this.iridescenceThicknessMinimum=e.iridescenceThicknessRange[0],this.iridescenceThicknessMaximum=e.iridescenceThicknessRange[1]),e.transmission!==void 0&&(this.transmission=e.transmission),e.thickness!==void 0&&(this.thickness=e.thickness),e.attenuationDistance!==void 0&&(this.attenuationDistance=e.attenuationDistance===null?1/0:e.attenuationDistance),e.attenuationColor!==void 0&&this.attenuationColor!==void 0&&this.attenuationColor.setHex(e.attenuationColor),e.anisotropy!==void 0&&(this.anisotropy=e.anisotropy),e.anisotropyRotation!==void 0&&(this.anisotropyRotation=e.anisotropyRotation),e.fog!==void 0&&(this.fog=e.fog),e.flatShading!==void 0&&(this.flatShading=e.flatShading),e.blending!==void 0&&(this.blending=e.blending),e.combine!==void 0&&(this.combine=e.combine),e.side!==void 0&&(this.side=e.side),e.shadowSide!==void 0&&(this.shadowSide=e.shadowSide),e.opacity!==void 0&&(this.opacity=e.opacity),e.transparent!==void 0&&(this.transparent=e.transparent),e.alphaTest!==void 0&&(this.alphaTest=e.alphaTest),e.alphaHash!==void 0&&(this.alphaHash=e.alphaHash),e.depthFunc!==void 0&&(this.depthFunc=e.depthFunc),e.depthTest!==void 0&&(this.depthTest=e.depthTest),e.depthWrite!==void 0&&(this.depthWrite=e.depthWrite),e.colorWrite!==void 0&&(this.colorWrite=e.colorWrite),e.clippingPlanes!==void 0&&(this.clippingPlanes=e.clippingPlanes.map(n=>new ln().fromJSON(n))),e.clipIntersection!==void 0&&(this.clipIntersection=e.clipIntersection),e.clipShadows!==void 0&&(this.clipShadows=e.clipShadows),e.depthPacking!==void 0&&(this.depthPacking=e.depthPacking),e.blendSrc!==void 0&&(this.blendSrc=e.blendSrc),e.blendDst!==void 0&&(this.blendDst=e.blendDst),e.blendEquation!==void 0&&(this.blendEquation=e.blendEquation),e.blendSrcAlpha!==void 0&&(this.blendSrcAlpha=e.blendSrcAlpha),e.blendDstAlpha!==void 0&&(this.blendDstAlpha=e.blendDstAlpha),e.blendEquationAlpha!==void 0&&(this.blendEquationAlpha=e.blendEquationAlpha),e.blendColor!==void 0&&this.blendColor!==void 0&&this.blendColor.setHex(e.blendColor),e.blendAlpha!==void 0&&(this.blendAlpha=e.blendAlpha),e.stencilWriteMask!==void 0&&(this.stencilWriteMask=e.stencilWriteMask),e.stencilFunc!==void 0&&(this.stencilFunc=e.stencilFunc),e.stencilRef!==void 0&&(this.stencilRef=e.stencilRef),e.stencilFuncMask!==void 0&&(this.stencilFuncMask=e.stencilFuncMask),e.stencilFail!==void 0&&(this.stencilFail=e.stencilFail),e.stencilZFail!==void 0&&(this.stencilZFail=e.stencilZFail),e.stencilZPass!==void 0&&(this.stencilZPass=e.stencilZPass),e.stencilWrite!==void 0&&(this.stencilWrite=e.stencilWrite),e.wireframe!==void 0&&(this.wireframe=e.wireframe),e.wireframeLinewidth!==void 0&&(this.wireframeLinewidth=e.wireframeLinewidth),e.wireframeLinecap!==void 0&&(this.wireframeLinecap=e.wireframeLinecap),e.wireframeLinejoin!==void 0&&(this.wireframeLinejoin=e.wireframeLinejoin),e.rotation!==void 0&&(this.rotation=e.rotation),e.linewidth!==void 0&&(this.linewidth=e.linewidth),e.linecap!==void 0&&(this.linecap=e.linecap),e.linejoin!==void 0&&(this.linejoin=e.linejoin),e.dashSize!==void 0&&(this.dashSize=e.dashSize),e.gapSize!==void 0&&(this.gapSize=e.gapSize),e.scale!==void 0&&(this.scale=e.scale),e.polygonOffset!==void 0&&(this.polygonOffset=e.polygonOffset),e.polygonOffsetFactor!==void 0&&(this.polygonOffsetFactor=e.polygonOffsetFactor),e.polygonOffsetUnits!==void 0&&(this.polygonOffsetUnits=e.polygonOffsetUnits),e.dithering!==void 0&&(this.dithering=e.dithering),e.alphaToCoverage!==void 0&&(this.alphaToCoverage=e.alphaToCoverage),e.premultipliedAlpha!==void 0&&(this.premultipliedAlpha=e.premultipliedAlpha),e.forceSinglePass!==void 0&&(this.forceSinglePass=e.forceSinglePass),e.allowOverride!==void 0&&(this.allowOverride=e.allowOverride),e.visible!==void 0&&(this.visible=e.visible),e.toneMapped!==void 0&&(this.toneMapped=e.toneMapped),e.userData!==void 0&&(this.userData=e.userData),e.vertexColors!==void 0&&(typeof e.vertexColors=="number"?this.vertexColors=e.vertexColors>0:this.vertexColors=e.vertexColors),e.size!==void 0&&(this.size=e.size),e.sizeAttenuation!==void 0&&(this.sizeAttenuation=e.sizeAttenuation),e.map!==void 0&&(this.map=t[e.map]||null),e.matcap!==void 0&&(this.matcap=t[e.matcap]||null),e.alphaMap!==void 0&&(this.alphaMap=t[e.alphaMap]||null),e.bumpMap!==void 0&&(this.bumpMap=t[e.bumpMap]||null),e.bumpScale!==void 0&&(this.bumpScale=e.bumpScale),e.normalMap!==void 0&&(this.normalMap=t[e.normalMap]||null),e.normalMapType!==void 0&&(this.normalMapType=e.normalMapType),e.normalScale!==void 0){let n=e.normalScale;Array.isArray(n)===!1&&(n=[n,n]),this.normalScale=new ne().fromArray(n)}return e.displacementMap!==void 0&&(this.displacementMap=t[e.displacementMap]||null),e.displacementScale!==void 0&&(this.displacementScale=e.displacementScale),e.displacementBias!==void 0&&(this.displacementBias=e.displacementBias),e.roughnessMap!==void 0&&(this.roughnessMap=t[e.roughnessMap]||null),e.metalnessMap!==void 0&&(this.metalnessMap=t[e.metalnessMap]||null),e.emissiveMap!==void 0&&(this.emissiveMap=t[e.emissiveMap]||null),e.emissiveIntensity!==void 0&&(this.emissiveIntensity=e.emissiveIntensity),e.specularMap!==void 0&&(this.specularMap=t[e.specularMap]||null),e.specularIntensityMap!==void 0&&(this.specularIntensityMap=t[e.specularIntensityMap]||null),e.specularColorMap!==void 0&&(this.specularColorMap=t[e.specularColorMap]||null),e.envMap!==void 0&&(this.envMap=t[e.envMap]||null),e.envMapRotation!==void 0&&this.envMapRotation.fromArray(e.envMapRotation),e.envMapIntensity!==void 0&&(this.envMapIntensity=e.envMapIntensity),e.reflectivity!==void 0&&(this.reflectivity=e.reflectivity),e.refractionRatio!==void 0&&(this.refractionRatio=e.refractionRatio),e.lightMap!==void 0&&(this.lightMap=t[e.lightMap]||null),e.lightMapIntensity!==void 0&&(this.lightMapIntensity=e.lightMapIntensity),e.aoMap!==void 0&&(this.aoMap=t[e.aoMap]||null),e.aoMapIntensity!==void 0&&(this.aoMapIntensity=e.aoMapIntensity),e.gradientMap!==void 0&&(this.gradientMap=t[e.gradientMap]||null),e.clearcoatMap!==void 0&&(this.clearcoatMap=t[e.clearcoatMap]||null),e.clearcoatRoughnessMap!==void 0&&(this.clearcoatRoughnessMap=t[e.clearcoatRoughnessMap]||null),e.clearcoatNormalMap!==void 0&&(this.clearcoatNormalMap=t[e.clearcoatNormalMap]||null),e.clearcoatNormalScale!==void 0&&(this.clearcoatNormalScale=new ne().fromArray(e.clearcoatNormalScale)),e.diffuseRoughnessMap!==void 0&&(this.diffuseRoughnessMap=t[e.diffuseRoughnessMap]||null),e.iridescenceMap!==void 0&&(this.iridescenceMap=t[e.iridescenceMap]||null),e.iridescenceThicknessMap!==void 0&&(this.iridescenceThicknessMap=t[e.iridescenceThicknessMap]||null),e.transmissionMap!==void 0&&(this.transmissionMap=t[e.transmissionMap]||null),e.thicknessMap!==void 0&&(this.thicknessMap=t[e.thicknessMap]||null),e.anisotropyMap!==void 0&&(this.anisotropyMap=t[e.anisotropyMap]||null),e.sheenColorMap!==void 0&&(this.sheenColorMap=t[e.sheenColorMap]||null),e.sheenRoughnessMap!==void 0&&(this.sheenRoughnessMap=t[e.sheenRoughnessMap]||null),this}clone(){return new this.constructor().copy(this)}copy(e){this.name=e.name,this.blending=e.blending,this.side=e.side,this.vertexColors=e.vertexColors,this.opacity=e.opacity,this.transparent=e.transparent,this.blendSrc=e.blendSrc,this.blendDst=e.blendDst,this.blendEquation=e.blendEquation,this.blendSrcAlpha=e.blendSrcAlpha,this.blendDstAlpha=e.blendDstAlpha,this.blendEquationAlpha=e.blendEquationAlpha,this.blendColor.copy(e.blendColor),this.blendAlpha=e.blendAlpha,this.depthFunc=e.depthFunc,this.depthTest=e.depthTest,this.depthWrite=e.depthWrite,this.stencilWriteMask=e.stencilWriteMask,this.stencilFunc=e.stencilFunc,this.stencilRef=e.stencilRef,this.stencilFuncMask=e.stencilFuncMask,this.stencilFail=e.stencilFail,this.stencilZFail=e.stencilZFail,this.stencilZPass=e.stencilZPass,this.stencilWrite=e.stencilWrite;let t=e.clippingPlanes,n=null;if(t!==null){let s=t.length;n=new Array(s);for(let r=0;r!==s;++r)n[r]=t[r].clone()}return this.clippingPlanes=n,this.clipIntersection=e.clipIntersection,this.clipShadows=e.clipShadows,this.shadowSide=e.shadowSide,this.colorWrite=e.colorWrite,this.precision=e.precision,this.polygonOffset=e.polygonOffset,this.polygonOffsetFactor=e.polygonOffsetFactor,this.polygonOffsetUnits=e.polygonOffsetUnits,this.dithering=e.dithering,this.alphaTest=e.alphaTest,this.alphaHash=e.alphaHash,this.alphaToCoverage=e.alphaToCoverage,this.premultipliedAlpha=e.premultipliedAlpha,this.forceSinglePass=e.forceSinglePass,this.allowOverride=e.allowOverride,this.visible=e.visible,this.toneMapped=e.toneMapped,this.userData=JSON.parse(JSON.stringify(e.userData)),this}dispose(){this.dispatchEvent({type:"dispose"})}set needsUpdate(e){e===!0&&this.version++}},Gs=class extends Yn{constructor(e){super(),this.isSpriteMaterial=!0,this.type="SpriteMaterial",this.color=new Ze(16777215),this.map=null,this.alphaMap=null,this.rotation=0,this.sizeAttenuation=!0,this.transparent=!0,this.fog=!0,this.setValues(e)}copy(e){return super.copy(e),this.color.copy(e.color),this.map=e.map,this.alphaMap=e.alphaMap,this.rotation=e.rotation,this.sizeAttenuation=e.sizeAttenuation,this.fog=e.fog,this}},ws,br=new P,As=new P,Rs=new P,Cs=new ne,Mr=new ne,sf=new gt,Ya=new P,Sr=new P,$a=new P,Yh=new ne,Oc=new ne,$h=new ne,Or=class extends Zt{constructor(e=new Gs){if(super(),this.isSprite=!0,this.type="Sprite",ws===void 0){ws=new Nt;let t=new Float32Array([-.5,-.5,0,0,0,.5,-.5,0,1,0,.5,.5,0,1,1,-.5,.5,0,0,1]),n=new ko(t,5);ws.setIndex([0,1,2,0,2,3]),ws.setAttribute("position",new Ur(n,3,0,!1)),ws.setAttribute("uv",new Ur(n,2,3,!1))}this.geometry=ws,this.material=e,this.center=new ne(.5,.5),this.count=1}intersectsFrustum(e){return e.intersectsSprite(this)}raycast(e,t){e.camera===null&&Fe('Sprite: "Raycaster.camera" needs to be set in order to raycast against sprites.'),As.setFromMatrixScale(this.matrixWorld),sf.copy(e.camera.matrixWorld),this.modelViewMatrix.multiplyMatrices(e.camera.matrixWorldInverse,this.matrixWorld),Rs.setFromMatrixPosition(this.modelViewMatrix),e.camera.isPerspectiveCamera&&this.material.sizeAttenuation===!1&&As.multiplyScalar(-Rs.z);let n=this.material.rotation,s,r;n!==0&&(r=Math.cos(n),s=Math.sin(n));let a=this.center;Za(Ya.set(-.5,-.5,0),Rs,a,As,s,r),Za(Sr.set(.5,-.5,0),Rs,a,As,s,r),Za($a.set(.5,.5,0),Rs,a,As,s,r),Yh.set(0,0),Oc.set(1,0),$h.set(1,1);let o=e.ray.intersectTriangle(Ya,Sr,$a,!1,br);if(o===null&&(Za(Sr.set(-.5,.5,0),Rs,a,As,s,r),Oc.set(0,1),o=e.ray.intersectTriangle(Ya,$a,Sr,!1,br),o===null))return;let l=e.ray.origin.distanceTo(br);l<e.near||l>e.far||t.push({distance:l,point:br.clone(),uv:Hs.getInterpolation(br,Ya,Sr,$a,Yh,Oc,$h,new ne),face:null,object:this})}copy(e,t){return super.copy(e,t),e.center!==void 0&&this.center.copy(e.center),this.material=e.material,this.count=e.count,this}toJSON(e){let t=super.toJSON(e);return t.object.center=this.center.toArray(),t.object.count=this.count,t}};function Za(i,e,t,n,s,r){Cs.subVectors(i,t).addScalar(.5).multiply(n),s!==void 0?(Mr.x=r*Cs.x-s*Cs.y,Mr.y=s*Cs.x+r*Cs.y):Mr.copy(Cs),i.copy(e),i.x+=Mr.x,i.y+=Mr.y,i.applyMatrix4(sf)}var ci=new P,Fc=new P,Ja=new P,ja=new P,Fr=class{constructor(e=new P,t=new P(0,0,-1)){this.origin=e,this.direction=t}set(e,t){return this.origin.copy(e),this.direction.copy(t),this}copy(e){return this.origin.copy(e.origin),this.direction.copy(e.direction),this}at(e,t){return t.copy(this.origin).addScaledVector(this.direction,e)}lookAt(e){return this.direction.copy(e).sub(this.origin).normalize(),this}recast(e){return this.origin.copy(this.at(e,ci)),this}closestPointToPoint(e,t){t.subVectors(e,this.origin);let n=t.dot(this.direction);return n<0?t.copy(this.origin):t.copy(this.origin).addScaledVector(this.direction,n)}distanceToPoint(e){return Math.sqrt(this.distanceSqToPoint(e))}distanceSqToPoint(e){let t=ci.subVectors(e,this.origin).dot(this.direction);return t<0?this.origin.distanceToSquared(e):(ci.copy(this.origin).addScaledVector(this.direction,t),ci.distanceToSquared(e))}distanceSqToSegment(e,t,n,s){Fc.copy(e).add(t).multiplyScalar(.5),Ja.copy(t).sub(e).normalize(),ja.copy(this.origin).sub(Fc);let r=e.distanceTo(t)*.5,a=-this.direction.dot(Ja),o=ja.dot(this.direction),l=-ja.dot(Ja),c=ja.lengthSq(),u=Math.abs(1-a*a),h,d,f,g;if(u>0)if(h=a*l-o,d=a*o-l,g=r*u,h>=0)if(d>=-g)if(d<=g){let y=1/u;h*=y,d*=y,f=h*(h+a*d+2*o)+d*(a*h+d+2*l)+c}else d=r,h=Math.max(0,-(a*d+o)),f=-h*h+d*(d+2*l)+c;else d=-r,h=Math.max(0,-(a*d+o)),f=-h*h+d*(d+2*l)+c;else d<=-g?(h=Math.max(0,-(-a*r+o)),d=h>0?-r:Math.min(Math.max(-r,-l),r),f=-h*h+d*(d+2*l)+c):d<=g?(h=0,d=Math.min(Math.max(-r,-l),r),f=d*(d+2*l)+c):(h=Math.max(0,-(a*r+o)),d=h>0?r:Math.min(Math.max(-r,-l),r),f=-h*h+d*(d+2*l)+c);else d=a>0?-r:r,h=Math.max(0,-(a*d+o)),f=-h*h+d*(d+2*l)+c;return n&&n.copy(this.origin).addScaledVector(this.direction,h),s&&s.copy(Fc).addScaledVector(Ja,d),f}intersectSphere(e,t){if(e.radius<0)return null;ci.subVectors(e.center,this.origin);let n=ci.dot(this.direction),s=ci.dot(ci)-n*n,r=e.radius*e.radius;if(s>r)return null;let a=Math.sqrt(r-s),o=n-a,l=n+a;return l<0?null:o<0?this.at(l,t):this.at(o,t)}intersectsSphere(e){return e.radius<0?!1:this.distanceSqToPoint(e.center)<=e.radius*e.radius}distanceToPlane(e){let t=e.normal.dot(this.direction);if(t===0)return e.distanceToPoint(this.origin)===0?0:null;let n=-(this.origin.dot(e.normal)+e.constant)/t;return n>=0?n:null}intersectPlane(e,t){let n=this.distanceToPlane(e);return n===null?null:this.at(n,t)}intersectsPlane(e){let t=e.distanceToPoint(this.origin);return t===0||e.normal.dot(this.direction)*t<0}intersectBox(e,t){let n,s,r,a,o,l,c=1/this.direction.x,u=1/this.direction.y,h=1/this.direction.z,d=this.origin;return c>=0?(n=(e.min.x-d.x)*c,s=(e.max.x-d.x)*c):(n=(e.max.x-d.x)*c,s=(e.min.x-d.x)*c),u>=0?(r=(e.min.y-d.y)*u,a=(e.max.y-d.y)*u):(r=(e.max.y-d.y)*u,a=(e.min.y-d.y)*u),n>a||r>s||((r>n||isNaN(n))&&(n=r),(a<s||isNaN(s))&&(s=a),h>=0?(o=(e.min.z-d.z)*h,l=(e.max.z-d.z)*h):(o=(e.max.z-d.z)*h,l=(e.min.z-d.z)*h),n>l||o>s)||((o>n||n!==n)&&(n=o),(l<s||s!==s)&&(s=l),s<0)?null:this.at(n>=0?n:s,t)}intersectsBox(e){return this.intersectBox(e,ci)!==null}intersectTriangle(e,t,n,s,r){let a=this.origin,o=this.direction,l=o.x,c=o.y,u=o.z,h=e.x-a.x,d=e.y-a.y,f=e.z-a.z,g=t.x-a.x,y=t.y-a.y,m=t.z-a.z,p=n.x-a.x,x=n.y-a.y,T=n.z-a.z,M=Math.abs(l),w=Math.abs(c),S=Math.abs(u),v,E,k,R,D,O,I,U,F,X,B,j;if(M>=w&&M>=S?(k=l,O=h,F=g,j=p,l>=0?(v=c,E=u,R=d,D=f,I=y,U=m,X=x,B=T):(v=u,E=c,R=f,D=d,I=m,U=y,X=T,B=x)):w>=S?(k=c,O=d,F=y,j=x,c>=0?(v=u,E=l,R=f,D=h,I=m,U=g,X=T,B=p):(v=l,E=u,R=h,D=f,I=g,U=m,X=p,B=T)):(k=u,O=f,F=m,j=T,u>=0?(v=l,E=c,R=h,D=d,I=g,U=y,X=p,B=x):(v=c,E=l,R=d,D=h,I=y,U=g,X=x,B=p)),k===0)return null;let W=v/k,ee=E/k,oe=1/k,Ee=R-W*O,Ke=D-ee*O,Y=I-W*F,ve=U-ee*F,we=X-W*j,Ue=B-ee*j,xe=we*ve-Ue*Y,Oe=Ee*Ue-Ke*we,Mt=Y*Ke-ve*Ee;if(s){if(xe<0||Oe<0||Mt<0)return null}else if((xe<0||Oe<0||Mt<0)&&(xe>0||Oe>0||Mt>0))return null;let Be=xe+Oe+Mt;if(Be===0)return null;let je=oe*(xe*O+Oe*F+Mt*j);return(Be>0?je<0:je>0)?null:this.at(je/Be,r)}applyMatrix4(e){return this.origin.applyMatrix4(e),this.direction.transformDirection(e),this}equals(e){return e.origin.equals(this.origin)&&e.direction.equals(this.direction)}clone(){return new this.constructor().copy(this)}},Vs=class extends Yn{constructor(e){super(),this.isMeshBasicMaterial=!0,this.type="MeshBasicMaterial",this.color=new Ze(16777215),this.map=null,this.lightMap=null,this.lightMapIntensity=1,this.aoMap=null,this.aoMapIntensity=1,this.specularMap=null,this.alphaMap=null,this.envMap=null,this.envMapRotation=new Kn,this.combine=nl,this.reflectivity=1,this.refractionRatio=.98,this.wireframe=!1,this.wireframeLinewidth=1,this.wireframeLinecap="round",this.wireframeLinejoin="round",this.fog=!0,this.setValues(e)}copy(e){return super.copy(e),this.color.copy(e.color),this.map=e.map,this.lightMap=e.lightMap,this.lightMapIntensity=e.lightMapIntensity,this.aoMap=e.aoMap,this.aoMapIntensity=e.aoMapIntensity,this.specularMap=e.specularMap,this.alphaMap=e.alphaMap,this.envMap=e.envMap,this.envMapRotation.copy(e.envMapRotation),this.combine=e.combine,this.reflectivity=e.reflectivity,this.refractionRatio=e.refractionRatio,this.wireframe=e.wireframe,this.wireframeLinewidth=e.wireframeLinewidth,this.wireframeLinecap=e.wireframeLinecap,this.wireframeLinejoin=e.wireframeLinejoin,this.fog=e.fog,this}},Zh=new gt,$i=new Fr,Qa=new Ri,Jh=new P,eo=new P,to=new P,no=new P,jh=new P,Qh=new P,ed=new P,so=new ne,ro=new ne,ao=new ne,Bc=new xt,oo=new xt,td=new P,lo=new P,ft=class extends Zt{constructor(e=new Nt,t=new Vs){super(),this.isMesh=!0,this.type="Mesh",this.geometry=e,this.material=t,this.morphTargetDictionary=void 0,this.morphTargetInfluences=void 0,this.count=1,this.updateMorphTargets()}copy(e,t){return super.copy(e,t),e.morphTargetInfluences!==void 0?this.morphTargetInfluences=e.morphTargetInfluences.slice():this.morphTargetInfluences=void 0,e.morphTargetDictionary!==void 0?this.morphTargetDictionary=Object.assign({},e.morphTargetDictionary):this.morphTargetDictionary=void 0,this.material=Array.isArray(e.material)?e.material.slice():e.material,this.geometry=e.geometry,this.count=e.count,this}updateMorphTargets(){let t=this.geometry.morphAttributes,n=Object.keys(t);if(n.length>0){let s=t[n[0]];if(s!==void 0){this.morphTargetInfluences=[],this.morphTargetDictionary={};for(let r=0,a=s.length;r<a;r++){let o=s[r].name||String(r);this.morphTargetInfluences.push(0),this.morphTargetDictionary[o]=r}}}}getVertexPosition(e,t){return this.getVertexAttribute("position",e,t)}getVertexAttribute(e,t,n){let s=this.geometry,r=s.attributes[e],a=s.morphAttributes[e],o=s.morphTargetsRelative;n.fromBufferAttribute(r,t);let l=this.morphTargetInfluences;if(a&&l){oo.setScalar(0);for(let c=0,u=a.length;c<u;c++){let h=l[c];h!==0&&(Bc.fromBufferAttribute(a[c],t),o?oo.addScaledVector(Bc,h):oo.addScaledVector(Bc.sub(n),h))}n.add(oo)}return n}intersectsFrustum(e){return e.intersectsObject(this)}raycast(e,t){let n=this.geometry,s=this.material,r=this.matrixWorld;s!==void 0&&(n.boundingSphere===null&&n.computeBoundingSphere(),Qa.copy(n.boundingSphere),Qa.applyMatrix4(r),$i.copy(e.ray).recast(e.near),!(Qa.containsPoint($i.origin)===!1&&($i.intersectSphere(Qa,Jh)===null||$i.origin.distanceToSquared(Jh)>(e.far-e.near)**2))&&(Zh.copy(r).invert(),$i.copy(e.ray).applyMatrix4(Zh),!(n.boundingBox!==null&&$i.intersectsBox(n.boundingBox)===!1)&&this._computeIntersections(e,t,$i)))}_computeIntersections(e,t,n){let s,r=this.geometry,a=this.material,o=r.index,l=r.attributes.position,c=r.attributes.uv,u=r.attributes.uv1,h=r.attributes.normal,d=r.groups,f=r.drawRange;if(o!==null)if(Array.isArray(a))for(let g=0,y=d.length;g<y;g++){let m=d[g],p=a[m.materialIndex],x=Math.max(m.start,f.start),T=Math.min(o.count,Math.min(m.start+m.count,f.start+f.count));for(let M=x,w=T;M<w;M+=3){let S=o.getX(M),v=o.getX(M+1),E=o.getX(M+2);s=co(this,p,e,n,c,u,h,S,v,E),s&&(s.faceIndex=Math.floor(M/3),s.face.materialIndex=m.materialIndex,t.push(s))}}else{let g=Math.max(0,f.start),y=Math.min(o.count,f.start+f.count);for(let m=g,p=y;m<p;m+=3){let x=o.getX(m),T=o.getX(m+1),M=o.getX(m+2);s=co(this,a,e,n,c,u,h,x,T,M),s&&(s.faceIndex=Math.floor(m/3),t.push(s))}}else if(l!==void 0)if(Array.isArray(a))for(let g=0,y=d.length;g<y;g++){let m=d[g],p=a[m.materialIndex],x=Math.max(m.start,f.start),T=Math.min(l.count,Math.min(m.start+m.count,f.start+f.count));for(let M=x,w=T;M<w;M+=3){let S=M,v=M+1,E=M+2;s=co(this,p,e,n,c,u,h,S,v,E),s&&(s.faceIndex=Math.floor(M/3),s.face.materialIndex=m.materialIndex,t.push(s))}}else{let g=Math.max(0,f.start),y=Math.min(l.count,f.start+f.count);for(let m=g,p=y;m<p;m+=3){let x=m,T=m+1,M=m+2;s=co(this,a,e,n,c,u,h,x,T,M),s&&(s.faceIndex=Math.floor(m/3),t.push(s))}}}};function Xp(i,e,t,n,s,r,a,o){let l;if(e.side===sn?l=n.intersectTriangle(a,r,s,!0,o):l=n.intersectTriangle(s,r,a,e.side===Ni,o),l===null)return null;lo.copy(o),lo.applyMatrix4(i.matrixWorld);let c=t.ray.origin.distanceTo(lo);return c<t.near||c>t.far?null:{distance:c,point:lo.clone(),object:i}}function co(i,e,t,n,s,r,a,o,l,c){i.getVertexAttribute("position",o,eo),i.getVertexAttribute("position",l,to),i.getVertexAttribute("position",c,no);let u=Xp(i,e,t,n,eo,to,no,td);if(u){let h=new P;Hs.getBarycoord(td,eo,to,no,h),s&&(i.getVertexAttribute("uv",o,so),i.getVertexAttribute("uv",l,ro),i.getVertexAttribute("uv",c,ao),u.uv=new ne().addScaledVector(so,h.x).addScaledVector(ro,h.y).addScaledVector(ao,h.z)),r&&(i.getVertexAttribute("uv1",o,so),i.getVertexAttribute("uv1",l,ro),i.getVertexAttribute("uv1",c,ao),u.uv1=new ne().addScaledVector(so,h.x).addScaledVector(ro,h.y).addScaledVector(ao,h.z)),a&&(i.getVertexAttribute("normal",o,jh),i.getVertexAttribute("normal",l,Qh),i.getVertexAttribute("normal",c,ed),u.normal=new P().addScaledVector(jh,h.x).addScaledVector(Qh,h.y).addScaledVector(ed,h.z),u.normal.dot(n.direction)>0&&u.normal.multiplyScalar(-1));let d={a:o,b:l,c,normal:new P,materialIndex:0};Hs.getNormal(eo,to,no,d.normal),u.face=d,u.barycoord=h}return u}var Lo=class extends tn{constructor(e=null,t=1,n=1,s,r,a,o,l,c=wt,u=wt,h,d){super(null,a,o,l,c,u,s,r,h,d),this.isDataTexture=!0,this.image={data:e,width:t,height:n},this.generateMipmaps=!1,this.flipY=!1,this.unpackAlignment=1}};var Zi=new Ri,Kp=new ne(.5,.5),uo=new P,Ci=class{constructor(e=new ln,t=new ln,n=new ln,s=new ln,r=new ln,a=new ln){this.planes=[e,t,n,s,r,a]}set(e,t,n,s,r,a){let o=this.planes;return o[0].copy(e),o[1].copy(t),o[2].copy(n),o[3].copy(s),o[4].copy(r),o[5].copy(a),this}copy(e){let t=this.planes;for(let n=0;n<6;n++)t[n].copy(e.planes[n]);return this}setFromProjectionMatrix(e,t=xn,n=!1){let s=this.planes,r=e.elements,a=r[0],o=r[1],l=r[2],c=r[3],u=r[4],h=r[5],d=r[6],f=r[7],g=r[8],y=r[9],m=r[10],p=r[11],x=r[12],T=r[13],M=r[14],w=r[15];if(s[0].setComponents(c-a,f-u,p-g,w-x).normalize(),s[1].setComponents(c+a,f+u,p+g,w+x).normalize(),s[2].setComponents(c+o,f+h,p+y,w+T).normalize(),s[3].setComponents(c-o,f-h,p-y,w-T).normalize(),n)s[4].setComponents(l,d,m,M).normalize(),s[5].setComponents(c-l,f-d,p-m,w-M).normalize();else if(s[4].setComponents(c-l,f-d,p-m,w-M).normalize(),t===xn)s[5].setComponents(c+l,f+d,p+m,w+M).normalize();else if(t===Us)s[5].setComponents(l,d,m,M).normalize();else throw new Error("THREE.Frustum.setFromProjectionMatrix(): Invalid coordinate system: "+t);return this}intersectsObject(e){if(e.boundingSphere!==void 0)e.boundingSphere===null&&e.computeBoundingSphere(),Zi.copy(e.boundingSphere).applyMatrix4(e.matrixWorld);else{let t=e.geometry;t.boundingSphere===null&&t.computeBoundingSphere(),Zi.copy(t.boundingSphere).applyMatrix4(e.matrixWorld)}return this.intersectsSphere(Zi)}intersectsSprite(e){Zi.center.set(0,0,0);let t=Kp.distanceTo(e.center);return Zi.radius=.7071067811865476+t,Zi.applyMatrix4(e.matrixWorld),this.intersectsSphere(Zi)}intersectsSphere(e){let t=this.planes,n=e.center,s=-e.radius;for(let r=0;r<6;r++)if(t[r].distanceToPoint(n)<s)return!1;return!0}intersectsBox(e){let t=this.planes;for(let n=0;n<6;n++){let s=t[n];if(uo.x=s.normal.x>0?e.max.x:e.min.x,uo.y=s.normal.y>0?e.max.y:e.min.y,uo.z=s.normal.z>0?e.max.z:e.min.z,s.distanceToPoint(uo)<0)return!1}return!0}containsPoint(e){let t=this.planes;for(let n=0;n<6;n++)if(t[n].distanceToPoint(e)<0)return!1;return!0}clone(){return new this.constructor().copy(this)}},nd=new gt,No=class i{constructor(){this.coordinateSystem=xn,this._frustums=[],this._count=0}setFromArrayCamera(e){let t=e.cameras,n=this._frustums;for(let s=0;s<t.length;s++){let r=t[s];nd.multiplyMatrices(r.projectionMatrix,r.matrixWorldInverse),n[s]===void 0&&(n[s]=new Ci),n[s].setFromProjectionMatrix(nd,r.coordinateSystem,r.reversedDepth)}return this._count=t.length,this}getFrustum(e){return this._frustums[e]}intersectsObject(e){let t=this._frustums;for(let n=0;n<this._count;n++)if(t[n].intersectsObject(e))return!0;return!1}intersectsSprite(e){let t=this._frustums;for(let n=0;n<this._count;n++)if(t[n].intersectsSprite(e))return!0;return!1}intersectsSphere(e){let t=this._frustums;for(let n=0;n<this._count;n++)if(t[n].intersectsSphere(e))return!0;return!1}intersectsBox(e){let t=this._frustums;for(let n=0;n<this._count;n++)if(t[n].intersectsBox(e))return!0;return!1}containsPoint(e){let t=this._frustums;for(let n=0;n<this._count;n++)if(t[n].containsPoint(e))return!0;return!1}copy(e){this.coordinateSystem=e.coordinateSystem;let t=this._frustums,n=e._frustums;for(let s=0;s<e._count;s++)t[s]===void 0&&(t[s]=new Ci),t[s].copy(n[s]);return this._count=e._count,this}clone(){return new i().copy(this)}};var Br=class extends tn{constructor(e=[],t=pi,n,s,r,a,o,l,c,u){super(e,t,n,s,r,a,o,l,c,u),this.isCubeTexture=!0,this.flipY=!1}get images(){return this.image}set images(e){this.image=e}},ji=class extends tn{constructor(e,t,n,s,r,a,o,l,c){super(e,t,n,s,r,a,o,l,c),this.isCanvasTexture=!0,this.needsUpdate=!0}};var hi=class extends tn{constructor(e,t,n=Ln,s,r,a,o=wt,l=wt,c,u=Wn,h=1){if(u!==Wn&&u!==Jn)throw new Error("THREE.DepthTexture: format must be either THREE.DepthFormat or THREE.DepthStencilFormat");let d={width:e,height:t,depth:h};super(d,s,r,a,o,l,u,n,c),this.isDepthTexture=!0,this.flipY=!1,this.generateMipmaps=!1,this.compareFunction=null}copy(e){return super.copy(e),this.source=new Fs(Object.assign({},e.image)),this.compareFunction=e.compareFunction,this}toJSON(e){let t=super.toJSON(e);return t.compareFunction=this.compareFunction,t}},zr=class extends hi{constructor(e,t=Ln,n=pi,s,r,a=wt,o=wt,l,c=Wn){let u={width:e,height:e,depth:1},h=[u,u,u,u,u,u];super(e,e,t,n,s,r,a,o,l,c),this.image=h,this.isCubeDepthTexture=!0,this.isCubeTexture=!0}get images(){return this.image}set images(e){this.image=e}},Hr=class extends tn{constructor(e=null){super(),this.sourceTexture=e,this.isExternalTexture=!0}copy(e){return super.copy(e),this.sourceTexture=e.sourceTexture,this}},cn=class i extends Nt{constructor(e=1,t=1,n=1,s=1,r=1,a=1){super(),this.type="BoxGeometry",this.parameters={width:e,height:t,depth:n,widthSegments:s,heightSegments:r,depthSegments:a};let o=this;s=Math.floor(s),r=Math.floor(r),a=Math.floor(a);let l=[],c=[],u=[],h=[],d=0,f=0;g("z","y","x",-1,-1,n,t,e,a,r,0),g("z","y","x",1,-1,n,t,-e,a,r,1),g("x","z","y",1,1,e,n,t,s,a,2),g("x","z","y",1,-1,e,n,-t,s,a,3),g("x","y","z",1,-1,e,t,n,s,r,4),g("x","y","z",-1,-1,e,t,-n,s,r,5),this.setIndex(l),this.setAttribute("position",new et(c,3)),this.setAttribute("normal",new et(u,3)),this.setAttribute("uv",new et(h,2));function g(y,m,p,x,T,M,w,S,v,E,k){let R=M/v,D=w/E,O=M/2,I=w/2,U=S/2,F=v+1,X=E+1,B=0,j=0,W=new P;for(let ee=0;ee<X;ee++){let oe=ee*D-I;for(let Ee=0;Ee<F;Ee++){let Ke=Ee*R-O;W[y]=Ke*x,W[m]=oe*T,W[p]=U,c.push(W.x,W.y,W.z),W[y]=0,W[m]=0,W[p]=S>0?1:-1,u.push(W.x,W.y,W.z),h.push(Ee/v),h.push(1-ee/E),B+=1}}for(let ee=0;ee<E;ee++)for(let oe=0;oe<v;oe++){let Ee=d+oe+F*ee,Ke=d+oe+F*(ee+1),Y=d+(oe+1)+F*(ee+1),ve=d+(oe+1)+F*ee;l.push(Ee,Ke,ve),l.push(Ke,Y,ve),j+=6}o.addGroup(f,j,k),f+=j,d+=B}}copy(e){return super.copy(e),this.parameters=Object.assign({},e.parameters),this}static fromJSON(e){return new i(e.width,e.height,e.depth,e.widthSegments,e.heightSegments,e.depthSegments)}},Qi=class i extends Nt{constructor(e=1,t=1,n=4,s=8,r=1){super(),this.type="CapsuleGeometry",this.parameters={radius:e,height:t,capSegments:n,radialSegments:s,heightSegments:r},t=Math.max(0,t),n=Math.max(1,Math.floor(n)),s=Math.max(3,Math.floor(s)),r=Math.max(1,Math.floor(r));let a=[],o=[],l=[],c=[],u=t/2,h=Math.PI/2*e,d=t,f=2*h+d,g=n*2+r,y=s+1,m=new P,p=new P;for(let x=0;x<=g;x++){let T=0,M=0,w=0,S=0;if(x<=n){let k=x/n,R=k*Math.PI/2;M=-u-e*Math.cos(R),w=e*Math.sin(R),S=-e*Math.cos(R),T=k*h}else if(x<=n+r){let k=(x-n)/r;M=-u+k*t,w=e,S=0,T=h+k*d}else{let k=(x-n-r)/n,R=k*Math.PI/2;M=u+e*Math.sin(R),w=e*Math.cos(R),S=e*Math.sin(R),T=h+d+k*h}let v=Math.max(0,Math.min(1,T/f)),E=0;x===0?E=-.5/s:x===g&&(E=.5/s);for(let k=0;k<=s;k++){let R=k/s,D=R*Math.PI*2,O=Math.sin(D),I=Math.cos(D);p.x=-w*I,p.y=M,p.z=w*O,o.push(p.x,p.y,p.z),m.set(-w*I,S,w*O),m.normalize(),l.push(m.x,m.y,m.z),c.push(R+E,v)}if(x>0){let k=(x-1)*y;for(let R=0;R<s;R++){let D=k+R,O=k+R+1,I=x*y+R,U=x*y+R+1;a.push(D,O,I),a.push(O,U,I)}}}this.setIndex(a),this.setAttribute("position",new et(o,3)),this.setAttribute("normal",new et(l,3)),this.setAttribute("uv",new et(c,2))}copy(e){return super.copy(e),this.parameters=Object.assign({},e.parameters),this}static fromJSON(e){return new i(e.radius,e.height,e.capSegments,e.radialSegments,e.heightSegments)}};var nn=class i extends Nt{constructor(e=1,t=1,n=1,s=32,r=1,a=!1,o=0,l=Math.PI*2){super(),this.type="CylinderGeometry",this.parameters={radiusTop:e,radiusBottom:t,height:n,radialSegments:s,heightSegments:r,openEnded:a,thetaStart:o,thetaLength:l};let c=this;s=Math.floor(s),r=Math.floor(r);let u=[],h=[],d=[],f=[],g=0,y=[],m=n/2,p=0;x(),a===!1&&(e>0&&T(!0),t>0&&T(!1)),this.setIndex(u),this.setAttribute("position",new et(h,3)),this.setAttribute("normal",new et(d,3)),this.setAttribute("uv",new et(f,2));function x(){let M=new P,w=new P,S=0,v=(t-e)/n;for(let E=0;E<=r;E++){let k=[],R=E/r,D=R*(t-e)+e;for(let O=0;O<=s;O++){let I=O/s,U=I*l+o,F=Math.sin(U),X=Math.cos(U);w.x=D*F,w.y=-R*n+m,w.z=D*X,h.push(w.x,w.y,w.z),M.set(F,v,X).normalize(),d.push(M.x,M.y,M.z),f.push(I,1-R),k.push(g++)}y.push(k)}for(let E=0;E<s;E++)for(let k=0;k<r;k++){let R=y[k][E],D=y[k+1][E],O=y[k+1][E+1],I=y[k][E+1];(e>0||k!==0)&&(u.push(R,D,I),S+=3),(t>0||k!==r-1)&&(u.push(D,O,I),S+=3)}c.addGroup(p,S,0),p+=S}function T(M){let w=g,S=new ne,v=new P,E=0,k=M===!0?e:t,R=M===!0?1:-1;for(let O=1;O<=s;O++)h.push(0,m*R,0),d.push(0,R,0),f.push(.5,.5),g++;let D=g;for(let O=0;O<=s;O++){let U=O/s*l+o,F=Math.cos(U),X=Math.sin(U);v.x=k*X,v.y=m*R,v.z=k*F,h.push(v.x,v.y,v.z),d.push(0,R,0),S.x=F*.5+.5,S.y=X*.5*R+.5,f.push(S.x,S.y),g++}for(let O=0;O<s;O++){let I=w+O,U=D+O;M===!0?u.push(U,U+1,I):u.push(U+1,U,I),E+=3}c.addGroup(p,E,M===!0?1:2),p+=E}}copy(e){return super.copy(e),this.parameters=Object.assign({},e.parameters),this}static fromJSON(e){return new i(e.radiusTop,e.radiusBottom,e.height,e.radialSegments,e.heightSegments,e.openEnded,e.thetaStart,e.thetaLength)}};var mn=class{constructor(){this.type="Curve",this.arcLengthDivisions=200,this.needsUpdate=!1,this.cacheArcLengths=null}getPoint(){Ge("Curve: .getPoint() not implemented.")}getPointAt(e,t){let n=this.getUtoTmapping(e);return this.getPoint(n,t)}getPoints(e=5){let t=[];for(let n=0;n<=e;n++)t.push(this.getPoint(n/e));return t}getSpacedPoints(e=5){let t=[];for(let n=0;n<=e;n++)t.push(this.getPointAt(n/e));return t}getLength(){let e=this.getLengths();return e[e.length-1]}getLengths(e=this.arcLengthDivisions){if(this.cacheArcLengths&&this.cacheArcLengths.length===e+1&&!this.needsUpdate)return this.cacheArcLengths;this.needsUpdate=!1;let t=[],n,s=this.getPoint(0),r=0;t.push(0);for(let a=1;a<=e;a++)n=this.getPoint(a/e),r+=n.distanceTo(s),t.push(r),s=n;return this.cacheArcLengths=t,t}updateArcLengths(){this.needsUpdate=!0,this.getLengths()}getUtoTmapping(e,t=null){let n=this.getLengths(),s=0,r=n.length,a;t?a=t:a=e*n[r-1];let o=0,l=r-1,c;for(;o<=l;)if(s=Math.floor(o+(l-o)/2),c=n[s]-a,c<0)o=s+1;else if(c>0)l=s-1;else{l=s;break}if(s=l,n[s]===a)return s/(r-1);let u=n[s],d=n[s+1]-u,f=(a-u)/d;return(s+f)/(r-1)}getTangent(e,t){let s=e-1e-4,r=e+1e-4;s<0&&(s=0),r>1&&(r=1);let a=this.getPoint(s),o=this.getPoint(r),l=t||(a.isVector2?new ne:new P);return l.copy(o).sub(a).normalize(),l}getTangentAt(e,t){let n=this.getUtoTmapping(e);return this.getTangent(n,t)}computeFrenetFrames(e,t=!1){let n=new P,s=[],r=[],a=[],o=new P,l=new gt;for(let f=0;f<=e;f++){let g=f/e;s[f]=this.getTangentAt(g,new P)}r[0]=new P,a[0]=new P;let c=Number.MAX_VALUE,u=Math.abs(s[0].x),h=Math.abs(s[0].y),d=Math.abs(s[0].z);u<=c&&(c=u,n.set(1,0,0)),h<=c&&(c=h,n.set(0,1,0)),d<=c&&n.set(0,0,1),o.crossVectors(s[0],n).normalize(),r[0].crossVectors(s[0],o),a[0].crossVectors(s[0],r[0]);for(let f=1;f<=e;f++){if(r[f]=r[f-1].clone(),a[f]=a[f-1].clone(),o.crossVectors(s[f-1],s[f]),o.length()>Number.EPSILON){o.normalize();let g=Math.acos(Qe(s[f-1].dot(s[f]),-1,1));r[f].applyMatrix4(l.makeRotationAxis(o,g))}a[f].crossVectors(s[f],r[f])}if(t===!0){let f=Math.acos(Qe(r[0].dot(r[e]),-1,1));f/=e,s[0].dot(o.crossVectors(r[0],r[e]))>0&&(f=-f);for(let g=1;g<=e;g++)r[g].applyMatrix4(l.makeRotationAxis(s[g],f*g)),a[g].crossVectors(s[g],r[g])}return{tangents:s,normals:r,binormals:a}}clone(){return new this.constructor().copy(this)}copy(e){return this.arcLengthDivisions=e.arcLengthDivisions,this.cacheArcLengths=null,this}toJSON(){let e={metadata:{version:4.7,type:"Curve",generator:"Curve.toJSON"}};return e.arcLengthDivisions=this.arcLengthDivisions,e.type=this.type,e}fromJSON(e){return this.arcLengthDivisions=e.arcLengthDivisions,this.cacheArcLengths=null,this}},Ws=class extends mn{constructor(e=0,t=0,n=1,s=1,r=0,a=Math.PI*2,o=!1,l=0){super(),this.isEllipseCurve=!0,this.type="EllipseCurve",this.aX=e,this.aY=t,this.xRadius=n,this.yRadius=s,this.aStartAngle=r,this.aEndAngle=a,this.aClockwise=o,this.aRotation=l}getPoint(e,t=new ne){let n=t,s=Math.PI*2,r=this.aEndAngle-this.aStartAngle,a=Math.abs(r)<Number.EPSILON;for(;r<0;)r+=s;for(;r>s;)r-=s;r<Number.EPSILON&&(a?r=0:r=s),this.aClockwise===!0&&!a&&(r===s?r=-s:r=r-s);let o=this.aStartAngle+e*r,l=this.aX+this.xRadius*Math.cos(o),c=this.aY+this.yRadius*Math.sin(o);if(this.aRotation!==0){let u=Math.cos(this.aRotation),h=Math.sin(this.aRotation),d=l-this.aX,f=c-this.aY;l=d*u-f*h+this.aX,c=d*h+f*u+this.aY}return n.set(l,c)}copy(e){return super.copy(e),this.aX=e.aX,this.aY=e.aY,this.xRadius=e.xRadius,this.yRadius=e.yRadius,this.aStartAngle=e.aStartAngle,this.aEndAngle=e.aEndAngle,this.aClockwise=e.aClockwise,this.aRotation=e.aRotation,this}toJSON(){let e=super.toJSON();return e.aX=this.aX,e.aY=this.aY,e.xRadius=this.xRadius,e.yRadius=this.yRadius,e.aStartAngle=this.aStartAngle,e.aEndAngle=this.aEndAngle,e.aClockwise=this.aClockwise,e.aRotation=this.aRotation,e}fromJSON(e){return super.fromJSON(e),this.aX=e.aX,this.aY=e.aY,this.xRadius=e.xRadius,this.yRadius=e.yRadius,this.aStartAngle=e.aStartAngle,this.aEndAngle=e.aEndAngle,this.aClockwise=e.aClockwise,this.aRotation=e.aRotation,this}},Do=class extends Ws{constructor(e,t,n,s,r,a){super(e,t,n,n,s,r,a),this.isArcCurve=!0,this.type="ArcCurve"}};function Pu(){let i=0,e=0,t=0,n=0;function s(r,a,o,l){i=r,e=o,t=-3*r+3*a-2*o-l,n=2*r-2*a+o+l}return{initCatmullRom:function(r,a,o,l,c){s(a,o,c*(o-r),c*(l-a))},initNonuniformCatmullRom:function(r,a,o,l,c,u,h){let d=(a-r)/c-(o-r)/(c+u)+(o-a)/u,f=(o-a)/u-(l-a)/(u+h)+(l-o)/h;d*=u,f*=u,s(a,o,d,f)},calc:function(r){let a=r*r,o=a*r;return i+e*r+t*a+n*o}}}var id=new P,sd=new P,zc=new Pu,Hc=new Pu,Gc=new Pu,Uo=class extends mn{constructor(e=[],t=!1,n="centripetal",s=.5){super(),this.isCatmullRomCurve3=!0,this.type="CatmullRomCurve3",this.points=e,this.closed=t,this.curveType=n,this.tension=s}getPoint(e,t=new P){let n=t,s=this.points,r=s.length,a=(r-(this.closed?0:1))*e,o=Math.floor(a),l=a-o;this.closed?o+=o>0?0:(Math.floor(Math.abs(o)/r)+1)*r:l===0&&o===r-1&&(o=r-2,l=1);let c,u;this.closed||o>0?c=s[(o-1)%r]:(sd.subVectors(s[0],s[1]).add(s[0]),c=sd);let h=s[o%r],d=s[(o+1)%r];if(this.closed||o+2<r?u=s[(o+2)%r]:(id.subVectors(s[r-1],s[r-2]).add(s[r-1]),u=id),this.curveType==="centripetal"||this.curveType==="chordal"){let f=this.curveType==="chordal"?.5:.25,g=Math.pow(c.distanceToSquared(h),f),y=Math.pow(h.distanceToSquared(d),f),m=Math.pow(d.distanceToSquared(u),f);y<1e-4&&(y=1),g<1e-4&&(g=y),m<1e-4&&(m=y),zc.initNonuniformCatmullRom(c.x,h.x,d.x,u.x,g,y,m),Hc.initNonuniformCatmullRom(c.y,h.y,d.y,u.y,g,y,m),Gc.initNonuniformCatmullRom(c.z,h.z,d.z,u.z,g,y,m)}else this.curveType==="catmullrom"&&(zc.initCatmullRom(c.x,h.x,d.x,u.x,this.tension),Hc.initCatmullRom(c.y,h.y,d.y,u.y,this.tension),Gc.initCatmullRom(c.z,h.z,d.z,u.z,this.tension));return n.set(zc.calc(l),Hc.calc(l),Gc.calc(l)),n}copy(e){super.copy(e),this.points=[];for(let t=0,n=e.points.length;t<n;t++){let s=e.points[t];this.points.push(s.clone())}return this.closed=e.closed,this.curveType=e.curveType,this.tension=e.tension,this}toJSON(){let e=super.toJSON();e.points=[];for(let t=0,n=this.points.length;t<n;t++){let s=this.points[t];e.points.push(s.toArray())}return e.closed=this.closed,e.curveType=this.curveType,e.tension=this.tension,e}fromJSON(e){super.fromJSON(e),this.points=[];for(let t=0,n=e.points.length;t<n;t++){let s=e.points[t];this.points.push(new P().fromArray(s))}return this.closed=e.closed,this.curveType=e.curveType,this.tension=e.tension,this}};function rd(i,e,t,n,s){let r=(n-e)*.5,a=(s-t)*.5,o=i*i,l=i*o;return(2*t-2*n+r+a)*l+(-3*t+3*n-2*r-a)*o+r*i+t}function qp(i,e){let t=1-i;return t*t*e}function Yp(i,e){return 2*(1-i)*i*e}function $p(i,e){return i*i*e}function Tr(i,e,t,n){return qp(i,e)+Yp(i,t)+$p(i,n)}function Zp(i,e){let t=1-i;return t*t*t*e}function Jp(i,e){let t=1-i;return 3*t*t*i*e}function jp(i,e){return 3*(1-i)*i*i*e}function Qp(i,e){return i*i*i*e}function wr(i,e,t,n,s){return Zp(i,e)+Jp(i,t)+jp(i,n)+Qp(i,s)}var Gr=class extends mn{constructor(e=new ne,t=new ne,n=new ne,s=new ne){super(),this.isCubicBezierCurve=!0,this.type="CubicBezierCurve",this.v0=e,this.v1=t,this.v2=n,this.v3=s}getPoint(e,t=new ne){let n=t,s=this.v0,r=this.v1,a=this.v2,o=this.v3;return n.set(wr(e,s.x,r.x,a.x,o.x),wr(e,s.y,r.y,a.y,o.y)),n}copy(e){return super.copy(e),this.v0.copy(e.v0),this.v1.copy(e.v1),this.v2.copy(e.v2),this.v3.copy(e.v3),this}toJSON(){let e=super.toJSON();return e.v0=this.v0.toArray(),e.v1=this.v1.toArray(),e.v2=this.v2.toArray(),e.v3=this.v3.toArray(),e}fromJSON(e){return super.fromJSON(e),this.v0.fromArray(e.v0),this.v1.fromArray(e.v1),this.v2.fromArray(e.v2),this.v3.fromArray(e.v3),this}},Oo=class extends mn{constructor(e=new P,t=new P,n=new P,s=new P){super(),this.isCubicBezierCurve3=!0,this.type="CubicBezierCurve3",this.v0=e,this.v1=t,this.v2=n,this.v3=s}getPoint(e,t=new P){let n=t,s=this.v0,r=this.v1,a=this.v2,o=this.v3;return n.set(wr(e,s.x,r.x,a.x,o.x),wr(e,s.y,r.y,a.y,o.y),wr(e,s.z,r.z,a.z,o.z)),n}copy(e){return super.copy(e),this.v0.copy(e.v0),this.v1.copy(e.v1),this.v2.copy(e.v2),this.v3.copy(e.v3),this}toJSON(){let e=super.toJSON();return e.v0=this.v0.toArray(),e.v1=this.v1.toArray(),e.v2=this.v2.toArray(),e.v3=this.v3.toArray(),e}fromJSON(e){return super.fromJSON(e),this.v0.fromArray(e.v0),this.v1.fromArray(e.v1),this.v2.fromArray(e.v2),this.v3.fromArray(e.v3),this}},Vr=class extends mn{constructor(e=new ne,t=new ne){super(),this.isLineCurve=!0,this.type="LineCurve",this.v1=e,this.v2=t}getPoint(e,t=new ne){let n=t;return e===1?n.copy(this.v2):(n.copy(this.v2).sub(this.v1),n.multiplyScalar(e).add(this.v1)),n}getPointAt(e,t){return this.getPoint(e,t)}getTangent(e,t=new ne){return t.subVectors(this.v2,this.v1).normalize()}getTangentAt(e,t){return this.getTangent(e,t)}copy(e){return super.copy(e),this.v1.copy(e.v1),this.v2.copy(e.v2),this}toJSON(){let e=super.toJSON();return e.v1=this.v1.toArray(),e.v2=this.v2.toArray(),e}fromJSON(e){return super.fromJSON(e),this.v1.fromArray(e.v1),this.v2.fromArray(e.v2),this}},Fo=class extends mn{constructor(e=new P,t=new P){super(),this.isLineCurve3=!0,this.type="LineCurve3",this.v1=e,this.v2=t}getPoint(e,t=new P){let n=t;return e===1?n.copy(this.v2):(n.copy(this.v2).sub(this.v1),n.multiplyScalar(e).add(this.v1)),n}getPointAt(e,t){return this.getPoint(e,t)}getTangent(e,t=new P){return t.subVectors(this.v2,this.v1).normalize()}getTangentAt(e,t){return this.getTangent(e,t)}copy(e){return super.copy(e),this.v1.copy(e.v1),this.v2.copy(e.v2),this}toJSON(){let e=super.toJSON();return e.v1=this.v1.toArray(),e.v2=this.v2.toArray(),e}fromJSON(e){return super.fromJSON(e),this.v1.fromArray(e.v1),this.v2.fromArray(e.v2),this}},Wr=class extends mn{constructor(e=new ne,t=new ne,n=new ne){super(),this.isQuadraticBezierCurve=!0,this.type="QuadraticBezierCurve",this.v0=e,this.v1=t,this.v2=n}getPoint(e,t=new ne){let n=t,s=this.v0,r=this.v1,a=this.v2;return n.set(Tr(e,s.x,r.x,a.x),Tr(e,s.y,r.y,a.y)),n}copy(e){return super.copy(e),this.v0.copy(e.v0),this.v1.copy(e.v1),this.v2.copy(e.v2),this}toJSON(){let e=super.toJSON();return e.v0=this.v0.toArray(),e.v1=this.v1.toArray(),e.v2=this.v2.toArray(),e}fromJSON(e){return super.fromJSON(e),this.v0.fromArray(e.v0),this.v1.fromArray(e.v1),this.v2.fromArray(e.v2),this}},Bo=class extends mn{constructor(e=new P,t=new P,n=new P){super(),this.isQuadraticBezierCurve3=!0,this.type="QuadraticBezierCurve3",this.v0=e,this.v1=t,this.v2=n}getPoint(e,t=new P){let n=t,s=this.v0,r=this.v1,a=this.v2;return n.set(Tr(e,s.x,r.x,a.x),Tr(e,s.y,r.y,a.y),Tr(e,s.z,r.z,a.z)),n}copy(e){return super.copy(e),this.v0.copy(e.v0),this.v1.copy(e.v1),this.v2.copy(e.v2),this}toJSON(){let e=super.toJSON();return e.v0=this.v0.toArray(),e.v1=this.v1.toArray(),e.v2=this.v2.toArray(),e}fromJSON(e){return super.fromJSON(e),this.v0.fromArray(e.v0),this.v1.fromArray(e.v1),this.v2.fromArray(e.v2),this}},Xr=class extends mn{constructor(e=[]){super(),this.isSplineCurve=!0,this.type="SplineCurve",this.points=e}getPoint(e,t=new ne){let n=t,s=this.points,r=(s.length-1)*e,a=Math.floor(r),o=r-a,l=s[a===0?a:a-1],c=s[a],u=s[a>s.length-2?s.length-1:a+1],h=s[a>s.length-3?s.length-1:a+2];return n.set(rd(o,l.x,c.x,u.x,h.x),rd(o,l.y,c.y,u.y,h.y)),n}copy(e){super.copy(e),this.points=[];for(let t=0,n=e.points.length;t<n;t++){let s=e.points[t];this.points.push(s.clone())}return this}toJSON(){let e=super.toJSON();e.points=[];for(let t=0,n=this.points.length;t<n;t++){let s=this.points[t];e.points.push(s.toArray())}return e}fromJSON(e){super.fromJSON(e),this.points=[];for(let t=0,n=e.points.length;t<n;t++){let s=e.points[t];this.points.push(new ne().fromArray(s))}return this}},Yc=Object.freeze({__proto__:null,ArcCurve:Do,CatmullRomCurve3:Uo,CubicBezierCurve:Gr,CubicBezierCurve3:Oo,EllipseCurve:Ws,LineCurve:Vr,LineCurve3:Fo,QuadraticBezierCurve:Wr,QuadraticBezierCurve3:Bo,SplineCurve:Xr}),zo=class extends mn{constructor(){super(),this.type="CurvePath",this.curves=[],this.autoClose=!1,this.cacheLengths=null}add(e){this.curves.push(e)}closePath(){let e=this.curves[0].getPoint(0),t=this.curves[this.curves.length-1].getPoint(1);if(!e.equals(t)){let n=e.isVector2===!0?"LineCurve":"LineCurve3";this.curves.push(new Yc[n](t,e))}return this}getPoint(e,t){let n=e*this.getLength(),s=this.getCurveLengths(),r=0;for(;r<s.length;){if(s[r]>=n){let a=s[r]-n,o=this.curves[r],l=o.getLength(),c=l===0?0:1-a/l;return o.getPointAt(c,t)}r++}return null}getLength(){let e=this.getCurveLengths();return e[e.length-1]}updateArcLengths(){this.needsUpdate=!0,this.cacheLengths=null,this.getCurveLengths()}getCurveLengths(){if(this.cacheLengths&&this.cacheLengths.length===this.curves.length)return this.cacheLengths;let e=[],t=0;for(let n=0,s=this.curves.length;n<s;n++)t+=this.curves[n].getLength(),e.push(t);return this.cacheLengths=e,e}getSpacedPoints(e=40){let t=[];for(let n=0;n<=e;n++)t.push(this.getPoint(n/e));return this.autoClose&&t.push(t[0]),t}getPoints(e=12){let t=[],n;for(let s=0,r=this.curves;s<r.length;s++){let a=r[s],o=a.isEllipseCurve?e*2:a.isLineCurve||a.isLineCurve3?1:a.isSplineCurve?e*a.points.length:e,l=a.getPoints(o);for(let c=0;c<l.length;c++){let u=l[c];n&&n.equals(u)||(t.push(u),n=u)}}return this.autoClose&&t.length>1&&!t[t.length-1].equals(t[0])&&t.push(t[0]),t}copy(e){super.copy(e),this.curves=[];for(let t=0,n=e.curves.length;t<n;t++){let s=e.curves[t];this.curves.push(s.clone())}return this.autoClose=e.autoClose,this.cacheLengths=null,this}toJSON(){let e=super.toJSON();e.autoClose=this.autoClose,e.curves=[];for(let t=0,n=this.curves.length;t<n;t++){let s=this.curves[t];e.curves.push(s.toJSON())}return e}fromJSON(e){super.fromJSON(e),this.autoClose=e.autoClose,this.curves=[];for(let t=0,n=e.curves.length;t<n;t++){let s=e.curves[t];this.curves.push(new Yc[s.type]().fromJSON(s))}return this.cacheLengths=null,this}},Kr=class extends zo{constructor(e){super(),this.type="Path",this.currentPoint=new ne,e&&this.setFromPoints(e)}setFromPoints(e){this.moveTo(e[0].x,e[0].y);for(let t=1,n=e.length;t<n;t++)this.lineTo(e[t].x,e[t].y);return this}moveTo(e,t){return this.currentPoint.set(e,t),this}lineTo(e,t){let n=new Vr(this.currentPoint.clone(),new ne(e,t));return this.curves.push(n),this.currentPoint.set(e,t),this}quadraticCurveTo(e,t,n,s){let r=new Wr(this.currentPoint.clone(),new ne(e,t),new ne(n,s));return this.curves.push(r),this.currentPoint.set(n,s),this}bezierCurveTo(e,t,n,s,r,a){let o=new Gr(this.currentPoint.clone(),new ne(e,t),new ne(n,s),new ne(r,a));return this.curves.push(o),this.currentPoint.set(r,a),this}splineThru(e){let t=[this.currentPoint.clone()].concat(e),n=new Xr(t);return this.curves.push(n),this.currentPoint.copy(e[e.length-1]),this}arc(e,t,n,s,r,a){let o=this.currentPoint.x,l=this.currentPoint.y;return this.absarc(e+o,t+l,n,s,r,a),this}absarc(e,t,n,s,r,a){return this.absellipse(e,t,n,n,s,r,a),this}ellipse(e,t,n,s,r,a,o,l){let c=this.currentPoint.x,u=this.currentPoint.y;return this.absellipse(e+c,t+u,n,s,r,a,o,l),this}absellipse(e,t,n,s,r,a,o,l){let c=new Ws(e,t,n,s,r,a,o,l);if(this.curves.length>0){let h=c.getPoint(0);h.equals(this.currentPoint)||this.lineTo(h.x,h.y)}this.curves.push(c);let u=c.getPoint(1);return this.currentPoint.copy(u),this}copy(e){return super.copy(e),this.currentPoint.copy(e.currentPoint),this}toJSON(){let e=super.toJSON();return e.currentPoint=this.currentPoint.toArray(),e}fromJSON(e){return super.fromJSON(e),this.currentPoint.fromArray(e.currentPoint),this}},di=class extends Kr{constructor(e){super(e),this.uuid=Oi(),this.type="Shape",this.holes=[]}getPointsHoles(e){let t=[];for(let n=0,s=this.holes.length;n<s;n++)t[n]=this.holes[n].getPoints(e);return t}extractPoints(e){return{shape:this.getPoints(e),holes:this.getPointsHoles(e)}}copy(e){super.copy(e),this.holes=[];for(let t=0,n=e.holes.length;t<n;t++){let s=e.holes[t];this.holes.push(s.clone())}return this}toJSON(){let e=super.toJSON();e.uuid=this.uuid,e.holes=[];for(let t=0,n=this.holes.length;t<n;t++){let s=this.holes[t];e.holes.push(s.toJSON())}return e}fromJSON(e){super.fromJSON(e),this.uuid=e.uuid,this.holes=[];for(let t=0,n=e.holes.length;t<n;t++){let s=e.holes[t];this.holes.push(new Kr().fromJSON(s))}return this}};function em(i,e,t=2){let n=e&&e.length,s=n?e[0]*t:i.length,r=rf(i,0,s,t,!0),a=[];if(!r||r.next===r.prev)return a;let o,l,c;if(n&&(r=rm(i,e,r,t)),i.length>80*t){o=i[0],l=i[1];let u=o,h=l;for(let d=t;d<s;d+=t){let f=i[d],g=i[d+1];f<o&&(o=f),g<l&&(l=g),f>u&&(u=f),g>h&&(h=g)}c=Math.max(u-o,h-l),c=c!==0?32767/c:0}return qr(r,a,t,o,l,c,0),a}function rf(i,e,t,n,s){let r;if(s===gm(i,e,t,n)>0)for(let a=e;a<t;a+=n)r=ad(a/n|0,i[a],i[a+1],r);else for(let a=t-n;a>=e;a-=n)r=ad(a/n|0,i[a],i[a+1],r);return r&&Xs(r,r.next)&&($r(r),r=r.next),r}function es(i,e){if(!i)return i;e||(e=i);let t=i,n;do if(n=!1,!t.steiner&&(Xs(t,t.next)||Tt(t.prev,t,t.next)===0)){if($r(t),t=e=t.prev,t===t.next)break;n=!0}else t=t.next;while(n||t!==e);return e}function qr(i,e,t,n,s,r,a){if(!i)return;!a&&r&&um(i,n,s,r);let o=i;for(;i.prev!==i.next;){let l=i.prev,c=i.next;if(r?nm(i,n,s,r):tm(i)){e.push(l.i,i.i,c.i),$r(i),i=c.next,o=c.next;continue}if(i=c,i===o){a?a===1?(i=im(es(i),e),qr(i,e,t,n,s,r,2)):a===2&&sm(i,e,t,n,s,r):qr(es(i),e,t,n,s,r,1);break}}}function tm(i){let e=i.prev,t=i,n=i.next;if(Tt(e,t,n)>=0)return!1;let s=e.x,r=t.x,a=n.x,o=e.y,l=t.y,c=n.y,u=Math.min(s,r,a),h=Math.min(o,l,c),d=Math.max(s,r,a),f=Math.max(o,l,c),g=n.next;for(;g!==e;){if(g.x>=u&&g.x<=d&&g.y>=h&&g.y<=f&&Er(s,o,r,l,a,c,g.x,g.y)&&Tt(g.prev,g,g.next)>=0)return!1;g=g.next}return!0}function nm(i,e,t,n){let s=i.prev,r=i,a=i.next;if(Tt(s,r,a)>=0)return!1;let o=s.x,l=r.x,c=a.x,u=s.y,h=r.y,d=a.y,f=Math.min(o,l,c),g=Math.min(u,h,d),y=Math.max(o,l,c),m=Math.max(u,h,d),p=$c(f,g,e,t,n),x=$c(y,m,e,t,n),T=i.prevZ,M=i.nextZ;for(;T&&T.z>=p&&M&&M.z<=x;){if(T.x>=f&&T.x<=y&&T.y>=g&&T.y<=m&&T!==s&&T!==a&&Er(o,u,l,h,c,d,T.x,T.y)&&Tt(T.prev,T,T.next)>=0||(T=T.prevZ,M.x>=f&&M.x<=y&&M.y>=g&&M.y<=m&&M!==s&&M!==a&&Er(o,u,l,h,c,d,M.x,M.y)&&Tt(M.prev,M,M.next)>=0))return!1;M=M.nextZ}for(;T&&T.z>=p;){if(T.x>=f&&T.x<=y&&T.y>=g&&T.y<=m&&T!==s&&T!==a&&Er(o,u,l,h,c,d,T.x,T.y)&&Tt(T.prev,T,T.next)>=0)return!1;T=T.prevZ}for(;M&&M.z<=x;){if(M.x>=f&&M.x<=y&&M.y>=g&&M.y<=m&&M!==s&&M!==a&&Er(o,u,l,h,c,d,M.x,M.y)&&Tt(M.prev,M,M.next)>=0)return!1;M=M.nextZ}return!0}function im(i,e){let t=i;do{let n=t.prev,s=t.next.next;!Xs(n,s)&&of(n,t,t.next,s)&&Yr(n,s)&&Yr(s,n)&&(e.push(n.i,t.i,s.i),$r(t),$r(t.next),t=i=s),t=t.next}while(t!==i);return es(t)}function sm(i,e,t,n,s,r){let a=i;do{let o=a.next.next;for(;o!==a.prev;){if(a.i!==o.i&&fm(a,o)){let l=lf(a,o);a=es(a,a.next),l=es(l,l.next),qr(a,e,t,n,s,r,0),qr(l,e,t,n,s,r,0);return}o=o.next}a=a.next}while(a!==i)}function rm(i,e,t,n){let s=[];for(let r=0,a=e.length;r<a;r++){let o=e[r]*n,l=r<a-1?e[r+1]*n:i.length,c=rf(i,o,l,n,!1);c===c.next&&(c.steiner=!0),s.push(dm(c))}s.sort(am);for(let r=0;r<s.length;r++)t=om(s[r],t);return t}function am(i,e){let t=i.x-e.x;if(t===0&&(t=i.y-e.y,t===0)){let n=(i.next.y-i.y)/(i.next.x-i.x),s=(e.next.y-e.y)/(e.next.x-e.x);t=n-s}return t}function om(i,e){let t=lm(i,e);if(!t)return e;let n=lf(t,i);return es(n,n.next),es(t,t.next)}function lm(i,e){let t=e,n=i.x,s=i.y,r=-1/0,a;if(Xs(i,t))return t;do{if(Xs(i,t.next))return t.next;if(s<=t.y&&s>=t.next.y&&t.next.y!==t.y){let h=t.x+(s-t.y)*(t.next.x-t.x)/(t.next.y-t.y);if(h<=n&&h>r&&(r=h,a=t.x<t.next.x?t:t.next,h===n))return a}t=t.next}while(t!==e);if(!a)return null;let o=a,l=a.x,c=a.y,u=1/0;t=a;do{if(n>=t.x&&t.x>=l&&n!==t.x&&af(s<c?n:r,s,l,c,s<c?r:n,s,t.x,t.y)){let h=Math.abs(s-t.y)/(n-t.x);Yr(t,i)&&(h<u||h===u&&(t.x>a.x||t.x===a.x&&cm(a,t)))&&(a=t,u=h)}t=t.next}while(t!==o);return a}function cm(i,e){return Tt(i.prev,i,e.prev)<0&&Tt(e.next,i,i.next)<0}function um(i,e,t,n){let s=i;do s.z===0&&(s.z=$c(s.x,s.y,e,t,n)),s.prevZ=s.prev,s.nextZ=s.next,s=s.next;while(s!==i);s.prevZ.nextZ=null,s.prevZ=null,hm(s)}function hm(i){let e,t=1;do{let n=i,s;i=null;let r=null;for(e=0;n;){e++;let a=n,o=0;for(let c=0;c<t&&(o++,a=a.nextZ,!!a);c++);let l=t;for(;o>0||l>0&&a;)o!==0&&(l===0||!a||n.z<=a.z)?(s=n,n=n.nextZ,o--):(s=a,a=a.nextZ,l--),r?r.nextZ=s:i=s,s.prevZ=r,r=s;n=a}r.nextZ=null,t*=2}while(e>1);return i}function $c(i,e,t,n,s){return i=(i-t)*s|0,e=(e-n)*s|0,i=(i|i<<8)&16711935,i=(i|i<<4)&252645135,i=(i|i<<2)&858993459,i=(i|i<<1)&1431655765,e=(e|e<<8)&16711935,e=(e|e<<4)&252645135,e=(e|e<<2)&858993459,e=(e|e<<1)&1431655765,i|e<<1}function dm(i){let e=i,t=i;do(e.x<t.x||e.x===t.x&&e.y<t.y)&&(t=e),e=e.next;while(e!==i);return t}function af(i,e,t,n,s,r,a,o){return(s-a)*(e-o)>=(i-a)*(r-o)&&(i-a)*(n-o)>=(t-a)*(e-o)&&(t-a)*(r-o)>=(s-a)*(n-o)}function Er(i,e,t,n,s,r,a,o){return!(i===a&&e===o)&&af(i,e,t,n,s,r,a,o)}function fm(i,e){return i.next.i!==e.i&&i.prev.i!==e.i&&!pm(i,e)&&(Yr(i,e)&&Yr(e,i)&&mm(i,e)&&(Tt(i.prev,i,e.prev)||Tt(i,e.prev,e))||Xs(i,e)&&Tt(i.prev,i,i.next)>0&&Tt(e.prev,e,e.next)>0)}function Tt(i,e,t){return(e.y-i.y)*(t.x-e.x)-(e.x-i.x)*(t.y-e.y)}function Xs(i,e){return i.x===e.x&&i.y===e.y}function of(i,e,t,n){let s=fo(Tt(i,e,t)),r=fo(Tt(i,e,n)),a=fo(Tt(t,n,i)),o=fo(Tt(t,n,e));return!!(s!==r&&a!==o||s===0&&ho(i,t,e)||r===0&&ho(i,n,e)||a===0&&ho(t,i,n)||o===0&&ho(t,e,n))}function ho(i,e,t){return e.x<=Math.max(i.x,t.x)&&e.x>=Math.min(i.x,t.x)&&e.y<=Math.max(i.y,t.y)&&e.y>=Math.min(i.y,t.y)}function fo(i){return i>0?1:i<0?-1:0}function pm(i,e){let t=i;do{if(t.i!==i.i&&t.next.i!==i.i&&t.i!==e.i&&t.next.i!==e.i&&of(t,t.next,i,e))return!0;t=t.next}while(t!==i);return!1}function Yr(i,e){return Tt(i.prev,i,i.next)<0?Tt(i,e,i.next)>=0&&Tt(i,i.prev,e)>=0:Tt(i,e,i.prev)<0||Tt(i,i.next,e)<0}function mm(i,e){let t=i,n=!1,s=(i.x+e.x)/2,r=(i.y+e.y)/2;do t.y>r!=t.next.y>r&&t.next.y!==t.y&&s<(t.next.x-t.x)*(r-t.y)/(t.next.y-t.y)+t.x&&(n=!n),t=t.next;while(t!==i);return n}function lf(i,e){let t=Zc(i.i,i.x,i.y),n=Zc(e.i,e.x,e.y),s=i.next,r=e.prev;return i.next=e,e.prev=i,t.next=s,s.prev=t,n.next=t,t.prev=n,r.next=n,n.prev=r,n}function ad(i,e,t,n){let s=Zc(i,e,t);return n?(s.next=n.next,s.prev=n,n.next.prev=s,n.next=s):(s.prev=s,s.next=s),s}function $r(i){i.next.prev=i.prev,i.prev.next=i.next,i.prevZ&&(i.prevZ.nextZ=i.nextZ),i.nextZ&&(i.nextZ.prevZ=i.prevZ)}function Zc(i,e,t){return{i,x:e,y:t,prev:null,next:null,z:0,prevZ:null,nextZ:null,steiner:!1}}function gm(i,e,t,n){let s=0;for(let r=e,a=t-n;r<t;r+=n)s+=(i[a]-i[r])*(i[r+1]+i[a+1]),a=r;return s}var Jc=class{static triangulate(e,t,n=2){return em(e,t,n)}},Vn=class i{static area(e){let t=e.length,n=0;for(let s=t-1,r=0;r<t;s=r++)n+=e[s].x*e[r].y-e[r].x*e[s].y;return n*.5}static isClockWise(e){return i.area(e)<0}static triangulateShape(e,t){let n=[],s=[],r=[];od(e),ld(n,e);let a=e.length;t.forEach(od);for(let l=0;l<t.length;l++)s.push(a),a+=t[l].length,ld(n,t[l]);let o=Jc.triangulate(n,s);for(let l=0;l<o.length;l+=3)r.push(o.slice(l,l+3));return r}};function od(i){let e=i.length;e>2&&i[e-1].equals(i[0])&&i.pop()}function ld(i,e){for(let t=0;t<e.length;t++)i.push(e[t].x),i.push(e[t].y)}var ts=class i extends Nt{constructor(e=new di([new ne(.5,.5),new ne(-.5,.5),new ne(-.5,-.5),new ne(.5,-.5)]),t={}){super(),this.type="ExtrudeGeometry",this.parameters={shapes:e,options:t},e=Array.isArray(e)?e:[e];let n=this,s=[],r=[];for(let o=0,l=e.length;o<l;o++){let c=e[o];a(c)}this.setAttribute("position",new et(s,3)),this.setAttribute("uv",new et(r,2)),this.computeVertexNormals();function a(o){let l=[],c=t.curveSegments!==void 0?t.curveSegments:12,u=t.steps!==void 0?t.steps:1,h=t.depth!==void 0?t.depth:1,d=t.bevelEnabled!==void 0?t.bevelEnabled:!0,f=t.bevelThickness!==void 0?t.bevelThickness:.2,g=t.bevelSize!==void 0?t.bevelSize:f-.1,y=t.bevelOffset!==void 0?t.bevelOffset:0,m=t.bevelSegments!==void 0?t.bevelSegments:3,p=t.extrudePath,x=t.UVGenerator!==void 0?t.UVGenerator:ym,T,M=!1,w,S,v,E;if(p){T=p.getSpacedPoints(u),M=!0,d=!1;let te=p.isCatmullRomCurve3?p.closed:!1;w=p.computeFrenetFrames(u,te),S=new P,v=new P,E=new P}d||(m=0,f=0,g=0,y=0);let k=o.extractPoints(c),R=k.shape,D=k.holes;!Vn.isClockWise(R)&&(R=R.reverse());for(let te=0,he=D.length;te<he;te++){let le=D[te];Vn.isClockWise(le)&&(D[te]=le.reverse())}function I(te){let le=10000000000000001e-36,Te=te[0];for(let ge=1;ge<=te.length;ge++){let qe=ge%te.length,Ne=te[qe],tt=Ne.x-Te.x,st=Ne.y-Te.y,ct=tt*tt+st*st,N=Math.max(Math.abs(Ne.x),Math.abs(Ne.y),Math.abs(Te.x),Math.abs(Te.y)),It=le*N*N;if(ct<=It){te.splice(qe,1),ge--;continue}Te=Ne}}I(R),D.forEach(I);let U=D.length,F=R;for(let te=0;te<U;te++){let he=D[te];R=R.concat(he)}function X(te,he,le){return he||Fe("ExtrudeGeometry: vec does not exist"),te.clone().addScaledVector(he,le)}let B=R.length;function j(te,he,le){let Te,ge,qe,Ne=te.x-he.x,tt=te.y-he.y,st=le.x-te.x,ct=le.y-te.y,N=Ne*Ne+tt*tt,It=Ne*ct-tt*st;if(Math.abs(It)>Number.EPSILON){let nt=Math.sqrt(N),pt=Math.sqrt(st*st+ct*ct),ce=he.x-tt/nt,At=he.y+Ne/nt,ze=le.x-ct/pt,We=le.y+st/pt,A=((ze-ce)*ct-(We-At)*st)/(Ne*ct-tt*st);Te=ce+Ne*A-te.x,ge=At+tt*A-te.y;let _=Te*Te+ge*ge;if(_<=2)return new ne(Te,ge);qe=Math.sqrt(_/2)}else{let nt=!1;Ne>Number.EPSILON?st>Number.EPSILON&&(nt=!0):Ne<-Number.EPSILON?st<-Number.EPSILON&&(nt=!0):Math.sign(tt)===Math.sign(ct)&&(nt=!0),nt?(Te=-tt,ge=Ne,qe=Math.sqrt(N)):(Te=Ne,ge=tt,qe=Math.sqrt(N/2))}return new ne(Te/qe,ge/qe)}let W=[];for(let te=0,he=F.length,le=he-1,Te=te+1;te<he;te++,le++,Te++)le===he&&(le=0),Te===he&&(Te=0),W[te]=j(F[te],F[le],F[Te]);let ee=[],oe,Ee=W.concat();for(let te=0,he=U;te<he;te++){let le=D[te];oe=[];for(let Te=0,ge=le.length,qe=ge-1,Ne=Te+1;Te<ge;Te++,qe++,Ne++)qe===ge&&(qe=0),Ne===ge&&(Ne=0),oe[Te]=j(le[Te],le[qe],le[Ne]);ee.push(oe),Ee=Ee.concat(oe)}let Ke;if(m===0)Ke=Vn.triangulateShape(F,D);else{let te=[],he=[];for(let le=0;le<m;le++){let Te=le/m,ge=f*Math.cos(Te*Math.PI/2),qe=g*Math.sin(Te*Math.PI/2)+y;for(let Ne=0,tt=F.length;Ne<tt;Ne++){let st=X(F[Ne],W[Ne],qe);Oe(st.x,st.y,-ge),Te===0&&te.push(st)}for(let Ne=0,tt=U;Ne<tt;Ne++){let st=D[Ne];oe=ee[Ne];let ct=[];for(let N=0,It=st.length;N<It;N++){let nt=X(st[N],oe[N],qe);Oe(nt.x,nt.y,-ge),Te===0&&ct.push(nt)}Te===0&&he.push(ct)}}Ke=Vn.triangulateShape(te,he)}let Y=Ke.length,ve=g+y;for(let te=0;te<B;te++){let he=d?X(R[te],Ee[te],ve):R[te];M?(v.copy(w.normals[0]).multiplyScalar(he.x),S.copy(w.binormals[0]).multiplyScalar(he.y),E.copy(T[0]).add(v).add(S),Oe(E.x,E.y,E.z)):Oe(he.x,he.y,0)}for(let te=1;te<=u;te++)for(let he=0;he<B;he++){let le=d?X(R[he],Ee[he],ve):R[he];M?(v.copy(w.normals[te]).multiplyScalar(le.x),S.copy(w.binormals[te]).multiplyScalar(le.y),E.copy(T[te]).add(v).add(S),Oe(E.x,E.y,E.z)):Oe(le.x,le.y,h/u*te)}for(let te=m-1;te>=0;te--){let he=te/m,le=f*Math.cos(he*Math.PI/2),Te=g*Math.sin(he*Math.PI/2)+y;for(let ge=0,qe=F.length;ge<qe;ge++){let Ne=X(F[ge],W[ge],Te);Oe(Ne.x,Ne.y,h+le)}for(let ge=0,qe=D.length;ge<qe;ge++){let Ne=D[ge];oe=ee[ge];for(let tt=0,st=Ne.length;tt<st;tt++){let ct=X(Ne[tt],oe[tt],Te);M?Oe(ct.x,ct.y+T[u-1].y,T[u-1].x+le):Oe(ct.x,ct.y,h+le)}}}we(),Ue();function we(){let te=s.length/3;if(d){let he=0,le=B*he;for(let Te=0;Te<Y;Te++){let ge=Ke[Te];Mt(ge[2]+le,ge[1]+le,ge[0]+le)}he=u+m*2,le=B*he;for(let Te=0;Te<Y;Te++){let ge=Ke[Te];Mt(ge[0]+le,ge[1]+le,ge[2]+le)}}else{for(let he=0;he<Y;he++){let le=Ke[he];Mt(le[2],le[1],le[0])}for(let he=0;he<Y;he++){let le=Ke[he];Mt(le[0]+B*u,le[1]+B*u,le[2]+B*u)}}n.addGroup(te,s.length/3-te,0)}function Ue(){let te=s.length/3,he=0;xe(F,he),he+=F.length;for(let le=0,Te=D.length;le<Te;le++){let ge=D[le];xe(ge,he),he+=ge.length}n.addGroup(te,s.length/3-te,1)}function xe(te,he){let le=te.length;for(;--le>=0;){let Te=le,ge=le-1;ge<0&&(ge=te.length-1);for(let qe=0,Ne=u+m*2;qe<Ne;qe++){let tt=B*qe,st=B*(qe+1),ct=he+Te+tt,N=he+ge+tt,It=he+ge+st,nt=he+Te+st;Be(ct,N,It,nt)}}}function Oe(te,he,le){l.push(te),l.push(he),l.push(le)}function Mt(te,he,le){je(te),je(he),je(le);let Te=s.length/3,ge=x.generateTopUV(n,s,Te-3,Te-2,Te-1);ot(ge[0]),ot(ge[1]),ot(ge[2])}function Be(te,he,le,Te){je(te),je(he),je(Te),je(he),je(le),je(Te);let ge=s.length/3,qe=x.generateSideWallUV(n,s,ge-6,ge-3,ge-2,ge-1);ot(qe[0]),ot(qe[1]),ot(qe[3]),ot(qe[1]),ot(qe[2]),ot(qe[3])}function je(te){s.push(l[te*3+0]),s.push(l[te*3+1]),s.push(l[te*3+2])}function ot(te){r.push(te.x),r.push(te.y)}}}copy(e){return super.copy(e),this.parameters=Object.assign({},e.parameters),this}toJSON(){let e=super.toJSON(),t=this.parameters.shapes,n=this.parameters.options;return vm(t,n,e)}static fromJSON(e,t){let n=[];for(let r=0,a=e.shapes.length;r<a;r++){let o=t[e.shapes[r]];n.push(o)}let s=e.options.extrudePath;return s!==void 0&&(e.options.extrudePath=new Yc[s.type]().fromJSON(s)),new i(n,e.options)}},ym={generateTopUV:function(i,e,t,n,s){let r=e[t*3],a=e[t*3+1],o=e[n*3],l=e[n*3+1],c=e[s*3],u=e[s*3+1];return[new ne(r,a),new ne(o,l),new ne(c,u)]},generateSideWallUV:function(i,e,t,n,s,r){let a=e[t*3],o=e[t*3+1],l=e[t*3+2],c=e[n*3],u=e[n*3+1],h=e[n*3+2],d=e[s*3],f=e[s*3+1],g=e[s*3+2],y=e[r*3],m=e[r*3+1],p=e[r*3+2];return Math.abs(o-u)<Math.abs(a-c)?[new ne(a,1-l),new ne(c,1-h),new ne(d,1-g),new ne(y,1-p)]:[new ne(o,1-l),new ne(u,1-h),new ne(f,1-g),new ne(m,1-p)]}};function vm(i,e,t){if(t.shapes=[],Array.isArray(i))for(let n=0,s=i.length;n<s;n++){let r=i[n];t.shapes.push(r.uuid)}else t.shapes.push(i.uuid);return t.options=Object.assign({},e),e.extrudePath!==void 0&&(t.options.extrudePath=e.extrudePath.toJSON()),t}var Zr=class i extends Nt{constructor(e=[new ne(0,-.5),new ne(.5,0),new ne(0,.5)],t=12,n=0,s=Math.PI*2){super(),this.type="LatheGeometry",this.parameters={points:e,segments:t,phiStart:n,phiLength:s},t=Math.floor(t),s=Qe(s,0,Math.PI*2);let r=[],a=[],o=[],l=[],c=[],u=1/t,h=new P,d=new ne,f=new P,g=new P,y=new P,m=0,p=0;for(let x=0;x<=e.length-1;x++)switch(x){case 0:m=e[x+1].x-e[x].x,p=e[x+1].y-e[x].y,f.x=p*1,f.y=-m,f.z=p*0,y.copy(f),f.normalize(),l.push(f.x,f.y,f.z);break;case e.length-1:y.normalize(),l.push(y.x,y.y,y.z);break;default:m=e[x+1].x-e[x].x,p=e[x+1].y-e[x].y,f.x=p*1,f.y=-m,f.z=p*0,g.copy(f),f.x+=y.x,f.y+=y.y,f.z+=y.z,f.normalize(),l.push(f.x,f.y,f.z),y.copy(g)}for(let x=0;x<=t;x++){let T=n+x*u*s,M=Math.sin(T),w=Math.cos(T);for(let S=0;S<=e.length-1;S++){h.x=e[S].x*M,h.y=e[S].y,h.z=e[S].x*w,a.push(h.x,h.y,h.z),d.x=x/t,d.y=S/(e.length-1),o.push(d.x,d.y);let v=l[3*S+0]*M,E=l[3*S+1],k=l[3*S+0]*w;c.push(v,E,k)}}for(let x=0;x<t;x++)for(let T=0;T<e.length-1;T++){let M=T+x*e.length,w=M,S=M+e.length,v=M+e.length+1,E=M+1;r.push(w,S,E),r.push(v,E,S)}this.setIndex(r),this.setAttribute("position",new et(a,3)),this.setAttribute("uv",new et(o,2)),this.setAttribute("normal",new et(c,3))}copy(e){return super.copy(e),this.parameters=Object.assign({},e.parameters),this}static fromJSON(e){return new i(e.points,e.segments,e.phiStart,e.phiLength)}};var _n=class i extends Nt{constructor(e=1,t=1,n=1,s=1){super(),this.type="PlaneGeometry",this.parameters={width:e,height:t,widthSegments:n,heightSegments:s};let r=e/2,a=t/2,o=Math.floor(n),l=Math.floor(s),c=o+1,u=l+1,h=e/o,d=t/l,f=[],g=[],y=[],m=[];for(let p=0;p<u;p++){let x=p*d-a;for(let T=0;T<c;T++){let M=T*h-r;g.push(M,-x,0),y.push(0,0,1),m.push(T/o),m.push(1-p/l)}}for(let p=0;p<l;p++)for(let x=0;x<o;x++){let T=x+c*p,M=x+c*(p+1),w=x+1+c*(p+1),S=x+1+c*p;f.push(T,M,S),f.push(M,w,S)}this.setIndex(f),this.setAttribute("position",new et(g,3)),this.setAttribute("normal",new et(y,3)),this.setAttribute("uv",new et(m,2))}copy(e){return super.copy(e),this.parameters=Object.assign({},e.parameters),this}static fromJSON(e){return new i(e.width,e.height,e.widthSegments,e.heightSegments)}};var Jr=class i extends Nt{constructor(e=new di([new ne(0,.5),new ne(-.5,-.5),new ne(.5,-.5)]),t=12){super(),this.type="ShapeGeometry",this.parameters={shapes:e,curveSegments:t};let n=[],s=[],r=[],a=[],o=0,l=0;if(Array.isArray(e)===!1)c(e);else for(let u=0;u<e.length;u++)c(e[u]),this.addGroup(o,l,u),o+=l,l=0;this.setIndex(n),this.setAttribute("position",new et(s,3)),this.setAttribute("normal",new et(r,3)),this.setAttribute("uv",new et(a,2));function c(u){let h=s.length/3,d=u.extractPoints(t),f=d.shape,g=d.holes;Vn.isClockWise(f)===!1&&(f=f.reverse());for(let m=0,p=g.length;m<p;m++){let x=g[m];Vn.isClockWise(x)===!0&&(g[m]=x.reverse())}let y=Vn.triangulateShape(f,g);for(let m=0,p=g.length;m<p;m++){let x=g[m];f=f.concat(x)}for(let m=0,p=f.length;m<p;m++){let x=f[m];s.push(x.x,x.y,0),r.push(0,0,1),a.push(x.x,x.y)}for(let m=0,p=y.length;m<p;m++){let x=y[m],T=x[0]+h,M=x[1]+h,w=x[2]+h;n.push(T,M,w),l+=3}}}copy(e){return super.copy(e),this.parameters=Object.assign({},e.parameters),this}toJSON(){let e=super.toJSON(),t=this.parameters.shapes;return xm(t,e)}static fromJSON(e,t){let n=[];for(let s=0,r=e.shapes.length;s<r;s++){let a=t[e.shapes[s]];n.push(a)}return new i(n,e.curveSegments)}};function xm(i,e){if(e.shapes=[],Array.isArray(i))for(let t=0,n=i.length;t<n;t++){let s=i[t];e.shapes.push(s.uuid)}else e.shapes.push(i.uuid);return e}var Pi=class i extends Nt{constructor(e=1,t=32,n=16,s=0,r=Math.PI*2,a=0,o=Math.PI){super(),this.type="SphereGeometry",this.parameters={radius:e,widthSegments:t,heightSegments:n,phiStart:s,phiLength:r,thetaStart:a,thetaLength:o},t=Math.max(3,Math.floor(t)),n=Math.max(2,Math.floor(n));let l=Math.min(a+o,Math.PI),c=0,u=[],h=new P,d=new P,f=[],g=[],y=[],m=[];for(let p=0;p<=n;p++){let x=[],T=p/n,M=a+T*o,w=e*Math.cos(M),S=Math.sqrt(e*e-w*w),v=0;p===0&&a===0?v=.5/t:p===n&&l===Math.PI&&(v=-.5/t);for(let E=0;E<=t;E++){let k=E/t,R=s+k*r;h.x=-S*Math.cos(R),h.y=w,h.z=S*Math.sin(R),g.push(h.x,h.y,h.z),d.copy(h).normalize(),y.push(d.x,d.y,d.z),m.push(k+v,1-T),x.push(c++)}u.push(x)}for(let p=0;p<n;p++)for(let x=0;x<t;x++){let T=u[p][x+1],M=u[p][x],w=u[p+1][x],S=u[p+1][x+1];(p!==0||a>0)&&f.push(T,M,S),(p!==n-1||l<Math.PI)&&f.push(M,w,S)}this.setIndex(f),this.setAttribute("position",new et(g,3)),this.setAttribute("normal",new et(y,3)),this.setAttribute("uv",new et(m,2))}copy(e){return super.copy(e),this.parameters=Object.assign({},e.parameters),this}static fromJSON(e){return new i(e.radius,e.widthSegments,e.heightSegments,e.phiStart,e.phiLength,e.thetaStart,e.thetaLength)}};var fi=class i extends Nt{constructor(e=1,t=.4,n=12,s=48,r=Math.PI*2,a=0,o=Math.PI*2){super(),this.type="TorusGeometry",this.parameters={radius:e,tube:t,radialSegments:n,tubularSegments:s,arc:r,thetaStart:a,thetaLength:o},n=Math.floor(n),s=Math.floor(s);let l=[],c=[],u=[],h=[],d=new P,f=new P,g=new P;for(let y=0;y<=n;y++){let m=a+y/n*o;for(let p=0;p<=s;p++){let x=p/s*r;f.x=(e+t*Math.cos(m))*Math.cos(x),f.y=(e+t*Math.cos(m))*Math.sin(x),f.z=t*Math.sin(m),c.push(f.x,f.y,f.z),d.x=e*Math.cos(x),d.y=e*Math.sin(x),g.subVectors(f,d).normalize(),u.push(g.x,g.y,g.z),h.push(p/s),h.push(y/n)}}for(let y=1;y<=n;y++)for(let m=1;m<=s;m++){let p=(s+1)*y+m-1,x=(s+1)*(y-1)+m-1,T=(s+1)*(y-1)+m,M=(s+1)*y+m;l.push(p,x,M),l.push(x,T,M)}this.setIndex(l),this.setAttribute("position",new et(c,3)),this.setAttribute("normal",new et(u,3)),this.setAttribute("uv",new et(h,2))}copy(e){return super.copy(e),this.parameters=Object.assign({},e.parameters),this}static fromJSON(e){return new i(e.radius,e.tube,e.radialSegments,e.tubularSegments,e.arc,e.thetaStart,e.thetaLength)}};function cs(i){let e={};for(let t in i){e[t]={};for(let n in i[t]){let s=i[t][n];if(cd(s))s.isRenderTargetTexture?(Ge("UniformsUtils: Textures of render targets cannot be cloned via cloneUniforms() or mergeUniforms()."),e[t][n]=null):e[t][n]=s.clone();else if(Array.isArray(s))if(cd(s[0])){let r=[];for(let a=0,o=s.length;a<o;a++)r[a]=s[a].clone();e[t][n]=r}else e[t][n]=s.slice();else e[t][n]=s}}return e}function Jt(i){let e={};for(let t=0;t<i.length;t++){let n=cs(i[t]);for(let s in n)e[s]=n[s]}return e}function cd(i){return i&&(i.isColor||i.isMatrix3||i.isMatrix4||i.isVector2||i.isVector3||i.isVector4||i.isTexture||i.isQuaternion)}function _m(i){let e=[];for(let t=0;t<i.length;t++)e.push(i[t].clone());return e}function Iu(i){let e=i.getRenderTarget();return e===null?i.outputColorSpace:e.isXRRenderTarget===!0?e.texture.colorSpace:at.workingColorSpace}var cf={clone:cs,merge:Jt},bm=`void main() {
	gl_Position = projectionMatrix * modelViewMatrix * vec4( position, 1.0 );
}`,Mm=`void main() {
	gl_FragColor = vec4( 1.0, 0.0, 0.0, 1.0 );
}`,$n=class extends Yn{constructor(e){super(),this.isShaderMaterial=!0,this.type="ShaderMaterial",this.defines={},this.uniforms={},this.uniformsGroups=[],this.vertexShader=bm,this.fragmentShader=Mm,this.linewidth=1,this.wireframe=!1,this.wireframeLinewidth=1,this.fog=!1,this.lights=!1,this.clipping=!1,this.forceSinglePass=!0,this.extensions={clipCullDistance:!1,multiDraw:!1},this.defaultAttributeValues={color:[1,1,1],uv:[0,0],uv1:[0,0]},this.index0AttributeName=void 0,this.uniformsNeedUpdate=!1,this.glslVersion=null,e!==void 0&&this.setValues(e)}copy(e){return super.copy(e),this.fragmentShader=e.fragmentShader,this.vertexShader=e.vertexShader,this.uniforms=cs(e.uniforms),this.uniformsGroups=_m(e.uniformsGroups),this.defines=Object.assign({},e.defines),this.linewidth=e.linewidth,this.wireframe=e.wireframe,this.wireframeLinewidth=e.wireframeLinewidth,this.fog=e.fog,this.lights=e.lights,this.clipping=e.clipping,this.extensions=Object.assign({},e.extensions),this.glslVersion=e.glslVersion,this.defaultAttributeValues=Object.assign({},e.defaultAttributeValues),this.index0AttributeName=e.index0AttributeName,this.uniformsNeedUpdate=e.uniformsNeedUpdate,this}toJSON(e){let t=super.toJSON(e);t.glslVersion=this.glslVersion,t.uniforms={};for(let s in this.uniforms){let a=this.uniforms[s].value;a&&a.isTexture?t.uniforms[s]={type:"t",value:a.toJSON(e).uuid}:a&&a.isColor?t.uniforms[s]={type:"c",value:a.getHex()}:a&&a.isVector2?t.uniforms[s]={type:"v2",value:a.toArray()}:a&&a.isVector3?t.uniforms[s]={type:"v3",value:a.toArray()}:a&&a.isVector4?t.uniforms[s]={type:"v4",value:a.toArray()}:a&&a.isMatrix3?t.uniforms[s]={type:"m3",value:a.toArray()}:a&&a.isMatrix4?t.uniforms[s]={type:"m4",value:a.toArray()}:t.uniforms[s]={value:a}}Object.keys(this.defines).length>0&&(t.defines=this.defines),t.vertexShader=this.vertexShader,t.fragmentShader=this.fragmentShader,t.lights=this.lights,t.clipping=this.clipping;let n={};for(let s in this.extensions)this.extensions[s]===!0&&(n[s]=!0);return Object.keys(n).length>0&&(t.extensions=n),t}fromJSON(e,t){if(super.fromJSON(e,t),e.uniforms!==void 0)for(let n in e.uniforms){let s=e.uniforms[n];switch(this.uniforms[n]={},s.type){case"t":this.uniforms[n].value=t[s.value]||null;break;case"c":this.uniforms[n].value=new Ze().setHex(s.value);break;case"v2":this.uniforms[n].value=new ne().fromArray(s.value);break;case"v3":this.uniforms[n].value=new P().fromArray(s.value);break;case"v4":this.uniforms[n].value=new xt().fromArray(s.value);break;case"m3":this.uniforms[n].value=new Xe().fromArray(s.value);break;case"m4":this.uniforms[n].value=new gt().fromArray(s.value);break;default:this.uniforms[n].value=s.value}}if(e.defines!==void 0&&(this.defines=e.defines),e.vertexShader!==void 0&&(this.vertexShader=e.vertexShader),e.fragmentShader!==void 0&&(this.fragmentShader=e.fragmentShader),e.glslVersion!==void 0&&(this.glslVersion=e.glslVersion),e.extensions!==void 0)for(let n in e.extensions)this.extensions[n]=e.extensions[n];return e.lights!==void 0&&(this.lights=e.lights),e.clipping!==void 0&&(this.clipping=e.clipping),this}},Ho=class extends $n{constructor(e){super(e),this.isRawShaderMaterial=!0,this.type="RawShaderMaterial"}},Ct=class extends Yn{constructor(e){super(),this.isMeshStandardMaterial=!0,this.type="MeshStandardMaterial",this.defines={STANDARD:""},this.color=new Ze(16777215),this.roughness=1,this.metalness=0,this.map=null,this.lightMap=null,this.lightMapIntensity=1,this.aoMap=null,this.aoMapIntensity=1,this.emissive=new Ze(0),this.emissiveIntensity=1,this.emissiveMap=null,this.bumpMap=null,this.bumpScale=1,this.normalMap=null,this.normalMapType=fa,this.normalScale=new ne(1,1),this.displacementMap=null,this.displacementScale=1,this.displacementBias=0,this.roughnessMap=null,this.metalnessMap=null,this.alphaMap=null,this.envMap=null,this.envMapRotation=new Kn,this.envMapIntensity=1,this.wireframe=!1,this.wireframeLinewidth=1,this.wireframeLinecap="round",this.wireframeLinejoin="round",this.flatShading=!1,this.fog=!0,this.setValues(e)}copy(e){return super.copy(e),this.defines={STANDARD:""},this.color.copy(e.color),this.roughness=e.roughness,this.metalness=e.metalness,this.map=e.map,this.lightMap=e.lightMap,this.lightMapIntensity=e.lightMapIntensity,this.aoMap=e.aoMap,this.aoMapIntensity=e.aoMapIntensity,this.emissive.copy(e.emissive),this.emissiveMap=e.emissiveMap,this.emissiveIntensity=e.emissiveIntensity,this.bumpMap=e.bumpMap,this.bumpScale=e.bumpScale,this.normalMap=e.normalMap,this.normalMapType=e.normalMapType,this.normalScale.copy(e.normalScale),this.displacementMap=e.displacementMap,this.displacementScale=e.displacementScale,this.displacementBias=e.displacementBias,this.roughnessMap=e.roughnessMap,this.metalnessMap=e.metalnessMap,this.alphaMap=e.alphaMap,this.envMap=e.envMap,this.envMapRotation.copy(e.envMapRotation),this.envMapIntensity=e.envMapIntensity,this.wireframe=e.wireframe,this.wireframeLinewidth=e.wireframeLinewidth,this.wireframeLinecap=e.wireframeLinecap,this.wireframeLinejoin=e.wireframeLinejoin,this.flatShading=e.flatShading,this.fog=e.fog,this}};var jr=class extends Yn{constructor(e){super(),this.isMeshPhongMaterial=!0,this.type="MeshPhongMaterial",this.color=new Ze(16777215),this.specular=new Ze(1118481),this.shininess=30,this.map=null,this.lightMap=null,this.lightMapIntensity=1,this.aoMap=null,this.aoMapIntensity=1,this.emissive=new Ze(0),this.emissiveIntensity=1,this.emissiveMap=null,this.bumpMap=null,this.bumpScale=1,this.normalMap=null,this.normalMapType=fa,this.normalScale=new ne(1,1),this.displacementMap=null,this.displacementScale=1,this.displacementBias=0,this.specularMap=null,this.alphaMap=null,this.envMap=null,this.envMapRotation=new Kn,this.combine=nl,this.reflectivity=1,this.envMapIntensity=1,this.refractionRatio=.98,this.wireframe=!1,this.wireframeLinewidth=1,this.wireframeLinecap="round",this.wireframeLinejoin="round",this.flatShading=!1,this.fog=!0,this.setValues(e)}copy(e){return super.copy(e),this.color.copy(e.color),this.specular.copy(e.specular),this.shininess=e.shininess,this.map=e.map,this.lightMap=e.lightMap,this.lightMapIntensity=e.lightMapIntensity,this.aoMap=e.aoMap,this.aoMapIntensity=e.aoMapIntensity,this.emissive.copy(e.emissive),this.emissiveMap=e.emissiveMap,this.emissiveIntensity=e.emissiveIntensity,this.bumpMap=e.bumpMap,this.bumpScale=e.bumpScale,this.normalMap=e.normalMap,this.normalMapType=e.normalMapType,this.normalScale.copy(e.normalScale),this.displacementMap=e.displacementMap,this.displacementScale=e.displacementScale,this.displacementBias=e.displacementBias,this.specularMap=e.specularMap,this.alphaMap=e.alphaMap,this.envMap=e.envMap,this.envMapRotation.copy(e.envMapRotation),this.combine=e.combine,this.reflectivity=e.reflectivity,this.envMapIntensity=e.envMapIntensity,this.refractionRatio=e.refractionRatio,this.wireframe=e.wireframe,this.wireframeLinewidth=e.wireframeLinewidth,this.wireframeLinecap=e.wireframeLinecap,this.wireframeLinejoin=e.wireframeLinejoin,this.flatShading=e.flatShading,this.fog=e.fog,this}};var Go=class extends Yn{constructor(e){super(),this.isMeshDepthMaterial=!0,this.type="MeshDepthMaterial",this.depthPacking=Gd,this.map=null,this.alphaMap=null,this.displacementMap=null,this.displacementScale=1,this.displacementBias=0,this.wireframe=!1,this.wireframeLinewidth=1,this.setValues(e)}copy(e){return super.copy(e),this.depthPacking=e.depthPacking,this.map=e.map,this.alphaMap=e.alphaMap,this.displacementMap=e.displacementMap,this.displacementScale=e.displacementScale,this.displacementBias=e.displacementBias,this.wireframe=e.wireframe,this.wireframeLinewidth=e.wireframeLinewidth,this}},Vo=class extends Yn{constructor(e){super(),this.isMeshDistanceMaterial=!0,this.type="MeshDistanceMaterial",this.map=null,this.alphaMap=null,this.displacementMap=null,this.displacementScale=1,this.displacementBias=0,this.setValues(e)}copy(e){return super.copy(e),this.map=e.map,this.alphaMap=e.alphaMap,this.displacementMap=e.displacementMap,this.displacementScale=e.displacementScale,this.displacementBias=e.displacementBias,this}};function Ps(i,e){return!i||i.constructor===e?i:typeof e.BYTES_PER_ELEMENT=="number"?new e(i):Array.prototype.slice.call(i)}function po(i){return i!==void 0&&i.inTangents!==void 0&&i.outTangents!==void 0}var Ii=class{constructor(e,t,n,s){this.parameterPositions=e,this._cachedIndex=0,this.resultBuffer=s!==void 0?s:new t.constructor(n),this.sampleValues=t,this.valueSize=n,this.settings=null,this.DefaultSettings_={}}evaluate(e){let t=this.parameterPositions,n=this._cachedIndex,s=t[n],r=t[n-1];n:{e:{let a;t:{i:if(!(e<s)){for(let o=n+2;;){if(s===void 0){if(e<r)break i;return n=t.length,this._cachedIndex=n,this.copySampleValue_(n-1)}if(n===o)break;if(r=s,s=t[++n],e<s)break e}a=t.length;break t}if(!(e>=r)){let o=t[1];e<o&&(n=2,r=o);for(let l=n-2;;){if(r===void 0)return this._cachedIndex=0,this.copySampleValue_(0);if(n===l)break;if(s=r,r=t[--n-1],e>=r)break e}a=n,n=0;break t}break n}for(;n<a;){let o=n+a>>>1;e<t[o]?a=o:n=o+1}if(s=t[n],r=t[n-1],r===void 0)return this._cachedIndex=0,this.copySampleValue_(0);if(s===void 0)return n=t.length,this._cachedIndex=n,this.copySampleValue_(n-1)}this._cachedIndex=n,this.intervalChanged_(n,r,s)}return this.interpolate_(n,r,e,s)}getSettings_(){return this.settings||this.DefaultSettings_}copySampleValue_(e){let t=this.resultBuffer,n=this.sampleValues,s=this.valueSize,r=e*s;for(let a=0;a!==s;++a)t[a]=n[r+a];return t}interpolate_(){throw new Error("THREE.Interpolant: Call to abstract method.")}intervalChanged_(){}},Wo=class extends Ii{constructor(e,t,n,s){super(e,t,n,s),this._weightPrev=-0,this._offsetPrev=-0,this._weightNext=-0,this._offsetNext=-0,this.DefaultSettings_={endingStart:Xc,endingEnd:Xc}}intervalChanged_(e,t,n){let s=this.parameterPositions,r=e-2,a=e+1,o=s[r],l=s[a];if(o===void 0)switch(this.getSettings_().endingStart){case Kc:r=e,o=2*t-n;break;case qc:r=s.length-2,o=t+s[r]-s[r+1];break;default:r=e,o=n}if(l===void 0)switch(this.getSettings_().endingEnd){case Kc:a=e,l=2*n-t;break;case qc:a=1,l=n+s[1]-s[0];break;default:a=e-1,l=t}let c=(n-t)*.5,u=this.valueSize;this._weightPrev=c/(t-o),this._weightNext=c/(l-n),this._offsetPrev=r*u,this._offsetNext=a*u}interpolate_(e,t,n,s){let r=this.resultBuffer,a=this.sampleValues,o=this.valueSize,l=e*o,c=l-o,u=this._offsetPrev,h=this._offsetNext,d=this._weightPrev,f=this._weightNext,g=(n-t)/(s-t),y=g*g,m=y*g,p=-d*m+2*d*y-d*g,x=(1+d)*m+(-1.5-2*d)*y+(-.5+d)*g+1,T=(-1-f)*m+(1.5+f)*y+.5*g,M=f*m-f*y;for(let w=0;w!==o;++w)r[w]=p*a[u+w]+x*a[c+w]+T*a[l+w]+M*a[h+w];return r}},Xo=class extends Ii{constructor(e,t,n,s){super(e,t,n,s)}interpolate_(e,t,n,s){let r=this.resultBuffer,a=this.sampleValues,o=this.valueSize,l=e*o,c=l-o,u=(n-t)/(s-t),h=1-u;for(let d=0;d!==o;++d)r[d]=a[c+d]*h+a[l+d]*u;return r}},Ko=class extends Ii{constructor(e,t,n,s){super(e,t,n,s)}interpolate_(e){return this.copySampleValue_(e-1)}},qo=class extends Ii{interpolate_(e,t,n,s){let r=this.resultBuffer,a=this.sampleValues,o=this.valueSize,l=e*o,c=l-o,u=this.inTangents,h=this.outTangents;if(!u||!h){let g=(n-t)/(s-t),y=1-g;for(let m=0;m!==o;++m)r[m]=a[c+m]*y+a[l+m]*g;return r}let d=o*2,f=e-1;for(let g=0;g!==o;++g){let y=a[c+g],m=a[l+g],p=f*d+g*2,x=h[p],T=h[p+1],M=e*d+g*2,w=u[M],S=u[M+1],v=Em(n,t,x,w,s);r[g]=uf(v,y,T,S,m)}return r}};function uf(i,e,t,n,s){let r=1-i;return r*r*r*e+3*r*r*i*t+3*r*i*i*n+i*i*i*s}function Sm(i,e,t,n,s){let r=1-i;return 3*r*r*(t-e)+6*r*i*(n-t)+3*i*i*(s-n)}function Em(i,e,t,n,s){let r=(i-e)/(s-e);for(let a=0;a<8;a++){let o=uf(r,e,t,n,s)-i;if(Math.abs(o)<1e-10)break;let l=Sm(r,e,t,n,s);if(Math.abs(l)<1e-10)break;r=Math.max(0,Math.min(1,r-o/l))}return r}var gn=class{constructor(e,t,n,s){if(e===void 0)throw new Error("THREE.KeyframeTrack: track name is undefined");if(t===void 0||t.length===0)throw new Error("THREE.KeyframeTrack: no keyframes in track named "+e);this.name=e,this.times=Ps(t,this.TimeBufferType),this.values=Ps(n,this.ValueBufferType),this.setInterpolation(s||this.DefaultInterpolation)}static toJSON(e){let t=e.constructor,n;if(t.toJSON!==this.toJSON)n=t.toJSON(e);else{n={name:e.name,times:Ps(e.times,Array),values:Ps(e.values,Array)};let s=e.getInterpolation();s!==e.DefaultInterpolation&&(n.interpolation=s),po(e.settings)&&(n.settings={inTangents:Ps(e.settings.inTangents,Array),outTangents:Ps(e.settings.outTangents,Array)})}return n.type=e.ValueTypeName,n}InterpolantFactoryMethodDiscrete(e){return new Ko(this.times,this.values,this.getValueSize(),e)}InterpolantFactoryMethodLinear(e){return new Xo(this.times,this.values,this.getValueSize(),e)}InterpolantFactoryMethodSmooth(e){return new Wo(this.times,this.values,this.getValueSize(),e)}InterpolantFactoryMethodBezier(e){let t=new qo(this.times,this.values,this.getValueSize(),e);return this.settings&&(t.inTangents=this.settings.inTangents,t.outTangents=this.settings.outTangents),t}setInterpolation(e){let t;switch(e){case Ar:t=this.InterpolantFactoryMethodDiscrete;break;case Ro:t=this.InterpolantFactoryMethodLinear;break;case vo:t=this.InterpolantFactoryMethodSmooth;break;case Wc:t=this.InterpolantFactoryMethodBezier;break}if(t===void 0){let n="unsupported interpolation for "+this.ValueTypeName+" keyframe track named "+this.name;if(this.createInterpolant===void 0)if(e!==this.DefaultInterpolation)this.setInterpolation(this.DefaultInterpolation);else throw new Error(n);return Ge("KeyframeTrack:",n),this}return this.createInterpolant=t,this}getInterpolation(){switch(this.createInterpolant){case this.InterpolantFactoryMethodDiscrete:return Ar;case this.InterpolantFactoryMethodLinear:return Ro;case this.InterpolantFactoryMethodSmooth:return vo;case this.InterpolantFactoryMethodBezier:return Wc}}getValueSize(){return this.values.length/this.times.length}shift(e){if(e!==0){let t=this.times;for(let n=0,s=t.length;n!==s;++n)t[n]+=e;po(this.settings)&&(ud(this.settings.inTangents,e),ud(this.settings.outTangents,e))}return this}scale(e){if(e!==1){let t=this.times;for(let n=0,s=t.length;n!==s;++n)t[n]*=e;po(this.settings)&&(hd(this.settings.inTangents,e),hd(this.settings.outTangents,e))}return this}trim(e,t){let n=this.times,s=n.length,r=0,a=s-1;for(;r!==s&&n[r]<e;)++r;for(;a!==-1&&n[a]>t;)--a;if(++a,r!==0||a!==s){r>=a&&(a=Math.max(a,1),r=a-1);let o=this.getValueSize();this.times=n.slice(r,a),this.values=this.values.slice(r*o,a*o)}return this}validate(){let e=!0,t=this.getValueSize();t-Math.floor(t)!==0&&(Fe("KeyframeTrack: Invalid value size in track.",this),e=!1);let n=this.times,s=this.values,r=n.length;r===0&&(Fe("KeyframeTrack: Track is empty.",this),e=!1);let a=null;for(let o=0;o!==r;o++){let l=n[o];if(typeof l=="number"&&isNaN(l)){Fe("KeyframeTrack: Time is not a valid number.",this,o,l),e=!1;break}if(a!==null&&a>l){Fe("KeyframeTrack: Out of order keys.",this,o,l,a),e=!1;break}a=l}if(s!==void 0&&wp(s))for(let o=0,l=s.length;o!==l;++o){let c=s[o];if(isNaN(c)){Fe("KeyframeTrack: Value is not a valid number.",this,o,c),e=!1;break}}return e}optimize(){let e=this.times.slice(),t=this.values.slice(),n=this.getValueSize(),s=this.getInterpolation()===vo,r=e.length-1,a=1;for(let o=1;o<r;++o){let l=!1,c=e[o],u=e[o+1];if(c!==u&&(o!==1||c!==e[0]))if(s)l=!0;else{let h=o*n,d=h-n,f=h+n;for(let g=0;g!==n;++g){let y=t[h+g];if(y!==t[d+g]||y!==t[f+g]){l=!0;break}}}if(l){if(o!==a){e[a]=e[o];let h=o*n,d=a*n;for(let f=0;f!==n;++f)t[d+f]=t[h+f]}++a}}if(r>0){e[a]=e[r];for(let o=r*n,l=a*n,c=0;c!==n;++c)t[l+c]=t[o+c];++a}return a!==e.length?(this.times=e.slice(0,a),this.values=t.slice(0,a*n)):(this.times=e,this.values=t),this}clone(){let e=this.times.slice(),t=this.values.slice(),n=this.constructor,s=new n(this.name,e,t);return s.createInterpolant=this.createInterpolant,po(this.settings)&&(s.settings={inTangents:this.settings.inTangents.slice(),outTangents:this.settings.outTangents.slice()}),s}};function ud(i,e){for(let t=0,n=i.length;t!==n;t+=2)i[t]+=e}function hd(i,e){for(let t=0,n=i.length;t!==n;t+=2)i[t]*=e}gn.prototype.ValueTypeName="";gn.prototype.TimeBufferType=Float32Array;gn.prototype.ValueBufferType=Float32Array;gn.prototype.DefaultInterpolation=Ro;var ki=class extends gn{constructor(e,t,n){super(e,t,n)}};ki.prototype.ValueTypeName="bool";ki.prototype.ValueBufferType=Array;ki.prototype.DefaultInterpolation=Ar;ki.prototype.InterpolantFactoryMethodLinear=void 0;ki.prototype.InterpolantFactoryMethodSmooth=void 0;var Yo=class extends gn{constructor(e,t,n,s){super(e,t,n,s)}};Yo.prototype.ValueTypeName="color";var $o=class extends gn{constructor(e,t,n,s){super(e,t,n,s)}};$o.prototype.ValueTypeName="number";var Zo=class extends Ii{constructor(e,t,n,s){super(e,t,n,s)}interpolate_(e,t,n,s){let r=this.resultBuffer,a=this.sampleValues,o=this.valueSize,l=(n-t)/(s-t),c=e*o;for(let u=c+o;c!==u;c+=4)$t.slerpFlat(r,0,a,c-o,a,c,l);return r}},Qr=class extends gn{constructor(e,t,n,s){super(e,t,n,s)}InterpolantFactoryMethodLinear(e){return new Zo(this.times,this.values,this.getValueSize(),e)}};Qr.prototype.ValueTypeName="quaternion";Qr.prototype.InterpolantFactoryMethodSmooth=void 0;var Li=class extends gn{constructor(e,t,n){super(e,t,n)}};Li.prototype.ValueTypeName="string";Li.prototype.ValueBufferType=Array;Li.prototype.DefaultInterpolation=Ar;Li.prototype.InterpolantFactoryMethodLinear=void 0;Li.prototype.InterpolantFactoryMethodSmooth=void 0;var Jo=class extends gn{constructor(e,t,n,s){super(e,t,n,s)}};Jo.prototype.ValueTypeName="vector";var jo=class{constructor(e,t,n){let s=this,r=!1,a=0,o=0,l,c=[];this.onStart=void 0,this.onLoad=e,this.onProgress=t,this.onError=n,this._abortController=null,this.itemStart=function(u){o++,r===!1&&s.onStart!==void 0&&s.onStart(u,a,o),r=!0},this.itemEnd=function(u){a++,s.onProgress!==void 0&&s.onProgress(u,a,o),a===o&&(r=!1,s.onLoad!==void 0&&s.onLoad())},this.itemError=function(u){s.onError!==void 0&&s.onError(u)},this.resolveURL=function(u){return u=u.normalize("NFC"),l?l(u):u},this.setURLModifier=function(u){return l=u,this},this.addHandler=function(u,h){return c.push(u,h),this},this.removeHandler=function(u){let h=c.indexOf(u);return h!==-1&&c.splice(h,2),this},this.getHandler=function(u){for(let h=0,d=c.length;h<d;h+=2){let f=c[h],g=c[h+1];if(f.global&&(f.lastIndex=0),f.test(u))return g}return null},this.abort=function(){return this.abortController.abort(),this._abortController=null,this}}get abortController(){return this._abortController||(this._abortController=new AbortController),this._abortController}},hf=new jo,Qo=class{constructor(e){this.manager=e!==void 0?e:hf,this.crossOrigin="anonymous",this.withCredentials=!1,this.path="",this.resourcePath="",this.requestHeader={},this.priority="auto",this.cache="default",typeof __THREE_DEVTOOLS__<"u"&&__THREE_DEVTOOLS__.dispatchEvent(new CustomEvent("observe",{detail:this}))}load(){}loadAsync(e,t){let n=this;return new Promise(function(s,r){n.load(e,s,t,r)})}parse(){}setCrossOrigin(e){return this.crossOrigin=e,this}setWithCredentials(e){return this.withCredentials=e,this}setPath(e){return this.path=e,this}setResourcePath(e){return this.resourcePath=e,this}setRequestHeader(e){return this.requestHeader=e,this}setPriority(e){return this.priority=e,this}setCache(e){return this.cache=e,this}abort(){return this}};Qo.DEFAULT_MATERIAL_NAME="__DEFAULT";var ea=class extends Zt{static registerNode(e){this.prototype._lightNode=e}constructor(e,t=1){super(),this.isLight=!0,this.type="Light",this.color=new Ze(e),this.intensity=t}copy(e,t){return super.copy(e,t),this.color.copy(e.color),this.intensity=e.intensity,this}toJSON(e){let t=super.toJSON(e);return t.object.color=this.color.getHex(),t.object.intensity=this.intensity,t}};var Vc=new gt,dd=new P,fd=new P,ta=class{constructor(e){this.camera=e,this.intensity=1,this.bias=0,this.biasNode=null,this.filterNode=null,this.shadowNode=null,this.normalBias=0,this.radius=1,this.blurSamples=8,this.mapSize=new ne(512,512),this.mapType=un,this.map=null,this.mapPass=null,this.matrix=new gt,this.autoUpdate=!0,this.needsUpdate=!1,this._frustum=new Ci,this._frameExtents=new ne(1,1),this._viewportCount=1,this._viewports=[new xt(0,0,1,1)]}getViewportCount(){return this._viewportCount}getCamera(){return this.camera}getFrustum(){return this._frustum}updateMatrices(e){let t=this.camera;dd.setFromMatrixPosition(e.matrixWorld),t.position.copy(dd),fd.setFromMatrixPosition(e.target.matrixWorld),t.lookAt(fd),t.updateMatrixWorld(),this._updateMatrix(t,this.matrix,this._frustum)}_updateMatrix(e,t,n,s){Vc.multiplyMatrices(e.projectionMatrix,e.matrixWorldInverse),n.setFromProjectionMatrix(Vc,e.coordinateSystem,e.reversedDepth);let r=this._frameExtents,a=s?s.z/r.x:1,o=s?s.w/r.y:1,l=s?s.x/r.x:0,c=s?s.y/r.y:0;e.coordinateSystem===Us||e.reversedDepth?t.set(.5*a,0,0,.5*a+l,0,.5*o,0,.5*o+c,0,0,1,0,0,0,0,1):t.set(.5*a,0,0,.5*a+l,0,.5*o,0,.5*o+c,0,0,.5,.5,0,0,0,1),t.multiply(Vc)}getViewport(e){return this._viewports[e]}getFrameExtents(){return this._frameExtents}dispose(){this.map&&this.map.dispose(),this.mapPass&&this.mapPass.dispose()}copy(e){return this.camera=e.camera.clone(),this.intensity=e.intensity,this.bias=e.bias,this.radius=e.radius,this.autoUpdate=e.autoUpdate,this.needsUpdate=e.needsUpdate,this.normalBias=e.normalBias,this.blurSamples=e.blurSamples,this.mapSize.copy(e.mapSize),this.mapType=e.mapType,this.biasNode=e.biasNode,this.filterNode=e.filterNode,this}clone(){return new this.constructor().copy(this)}toJSON(){let e={};return e.intensity=this.intensity,e.bias=this.bias,e.normalBias=this.normalBias,e.radius=this.radius,e.autoUpdate=this.autoUpdate,e.blurSamples=this.blurSamples,e.mapSize=this.mapSize.toArray(),e.mapType=this.mapType,e.camera=this.camera.toJSON(!1).object,delete e.camera.matrix,e}},mo=new P,go=new $t,zn=new P,na=class extends Zt{constructor(){super(),this.isCamera=!0,this.type="Camera",this.matrixWorldInverse=new gt,this.projectionMatrix=new gt,this.projectionMatrixInverse=new gt,this.coordinateSystem=xn,this._reversedDepth=!1}get reversedDepth(){return this._reversedDepth}copy(e,t){return super.copy(e,t),this.matrixWorldInverse.copy(e.matrixWorldInverse),this.projectionMatrix.copy(e.projectionMatrix),this.projectionMatrixInverse.copy(e.projectionMatrixInverse),this.coordinateSystem=e.coordinateSystem,this}getWorldDirection(e){return super.getWorldDirection(e).negate()}updateMatrixWorld(e){super.updateMatrixWorld(e),this.matrixWorld.decompose(mo,go,zn),zn.x===1&&zn.y===1&&zn.z===1?this.matrixWorldInverse.copy(this.matrixWorld).invert():this.matrixWorldInverse.compose(mo,go,zn.set(1,1,1)).invert()}updateWorldMatrix(e,t,n=!1){let s=super.updateWorldMatrix(e,t,n);return this.matrixWorld.decompose(mo,go,zn),zn.x===1&&zn.y===1&&zn.z===1?this.matrixWorldInverse.copy(this.matrixWorld).invert():this.matrixWorldInverse.compose(mo,go,zn.set(1,1,1)).invert(),s}clone(){return new this.constructor().copy(this)}},Ai=new P,pd=new ne,md=new ne,Gt=class extends na{constructor(e=50,t=1,n=.1,s=2e3){super(),this.isPerspectiveCamera=!0,this.type="PerspectiveCamera",this.fov=e,this.zoom=1,this.near=n,this.far=s,this.focus=10,this.aspect=t,this.view=null,this.filmGauge=35,this.filmOffset=0,this.updateProjectionMatrix()}copy(e,t){return super.copy(e,t),this.fov=e.fov,this.zoom=e.zoom,this.near=e.near,this.far=e.far,this.focus=e.focus,this.aspect=e.aspect,this.view=e.view===null?null:Object.assign({},e.view),this.filmGauge=e.filmGauge,this.filmOffset=e.filmOffset,this}setFocalLength(e){let t=.5*this.getFilmHeight()/e;this.fov=kr*2*Math.atan(t),this.updateProjectionMatrix()}getFocalLength(){let e=Math.tan(gc*.5*this.fov);return .5*this.getFilmHeight()/e}getEffectiveFOV(){return kr*2*Math.atan(Math.tan(gc*.5*this.fov)/this.zoom)}getFilmWidth(){return this.filmGauge*Math.min(this.aspect,1)}getFilmHeight(){return this.filmGauge/Math.max(this.aspect,1)}getViewBounds(e,t,n){Ai.set(-1,-1,.5).applyMatrix4(this.projectionMatrixInverse),t.set(Ai.x,Ai.y).multiplyScalar(-e/Ai.z),Ai.set(1,1,.5).applyMatrix4(this.projectionMatrixInverse),n.set(Ai.x,Ai.y).multiplyScalar(-e/Ai.z)}getViewSize(e,t){return this.getViewBounds(e,pd,md),t.subVectors(md,pd)}setViewOffset(e,t,n,s,r,a){this.aspect=e/t,this.view===null&&(this.view={enabled:!0,fullWidth:1,fullHeight:1,offsetX:0,offsetY:0,width:1,height:1}),this.view.enabled=!0,this.view.fullWidth=e,this.view.fullHeight=t,this.view.offsetX=n,this.view.offsetY=s,this.view.width=r,this.view.height=a,this.updateProjectionMatrix()}clearViewOffset(){this.view!==null&&(this.view.enabled=!1),this.updateProjectionMatrix()}updateProjectionMatrix(){let e=this.near,t=e*Math.tan(gc*.5*this.fov)/this.zoom,n=2*t,s=this.aspect*n,r=-.5*s,a=this.view;if(this.view!==null&&this.view.enabled){let l=a.fullWidth,c=a.fullHeight;r+=a.offsetX*s/l,t-=a.offsetY*n/c,s*=a.width/l,n*=a.height/c}let o=this.filmOffset;o!==0&&(r+=e*o/this.getFilmWidth()),this.projectionMatrix.makePerspective(r,r+s,t,t-n,e,this.far,this.coordinateSystem,this.reversedDepth),this.projectionMatrixInverse.copy(this.projectionMatrix).invert()}toJSON(e){let t=super.toJSON(e);return t.object.fov=this.fov,t.object.zoom=this.zoom,t.object.near=this.near,t.object.far=this.far,t.object.focus=this.focus,t.object.aspect=this.aspect,this.view!==null&&(t.object.view=Object.assign({},this.view)),t.object.filmGauge=this.filmGauge,t.object.filmOffset=this.filmOffset,t}},jc=class extends ta{constructor(){super(new Gt(50,1,.5,500)),this.isSpotLightShadow=!0,this.focus=1,this.aspect=1}updateMatrices(e){let t=this.camera,n=kr*2*e.angle*this.focus,s=this.mapSize.width/this.mapSize.height*this.aspect,r=e.distance||t.far;(n!==t.fov||s!==t.aspect||r!==t.far)&&(t.fov=n,t.aspect=s,t.far=r,t.updateProjectionMatrix()),super.updateMatrices(e)}copy(e){return super.copy(e),this.focus=e.focus,this.aspect=e.aspect,this}toJSON(){let e=super.toJSON();return e.focus=this.focus,e.aspect=this.aspect,e}},ia=class extends ea{constructor(e,t,n=0,s=Math.PI/3,r=0,a=2){super(e,t),this.isSpotLight=!0,this.type="SpotLight",this.position.copy(Zt.DEFAULT_UP),this.updateMatrix(),this.target=new Zt,this.distance=n,this.angle=s,this.penumbra=r,this.decay=a,this.map=null,this.shadow=new jc}get power(){return this.intensity*Math.PI}set power(e){this.intensity=e/Math.PI}dispose(){super.dispose(),this.shadow.dispose()}copy(e,t){return super.copy(e,t),this.distance=e.distance,this.angle=e.angle,this.penumbra=e.penumbra,this.decay=e.decay,this.target=e.target.clone(),this.map=e.map,this.shadow=e.shadow.clone(),this}toJSON(e){let t=super.toJSON(e);return t.object.distance=this.distance,t.object.angle=this.angle,t.object.decay=this.decay,t.object.penumbra=this.penumbra,t.object.target=this.target.uuid,this.map&&this.map.isTexture&&(t.object.map=this.map.toJSON(e).uuid),t.object.shadow=this.shadow.toJSON(),t}};var sa=class extends na{constructor(e=-1,t=1,n=1,s=-1,r=.1,a=2e3){super(),this.isOrthographicCamera=!0,this.type="OrthographicCamera",this.zoom=1,this.view=null,this.left=e,this.right=t,this.top=n,this.bottom=s,this.near=r,this.far=a,this.updateProjectionMatrix()}copy(e,t){return super.copy(e,t),this.left=e.left,this.right=e.right,this.top=e.top,this.bottom=e.bottom,this.near=e.near,this.far=e.far,this.zoom=e.zoom,this.view=e.view===null?null:Object.assign({},e.view),this}setViewOffset(e,t,n,s,r,a){this.view===null&&(this.view={enabled:!0,fullWidth:1,fullHeight:1,offsetX:0,offsetY:0,width:1,height:1}),this.view.enabled=!0,this.view.fullWidth=e,this.view.fullHeight=t,this.view.offsetX=n,this.view.offsetY=s,this.view.width=r,this.view.height=a,this.updateProjectionMatrix()}clearViewOffset(){this.view!==null&&(this.view.enabled=!1),this.updateProjectionMatrix()}updateProjectionMatrix(){let e=(this.right-this.left)/(2*this.zoom),t=(this.top-this.bottom)/(2*this.zoom),n=(this.right+this.left)/2,s=(this.top+this.bottom)/2,r=n-e,a=n+e,o=s+t,l=s-t;if(this.view!==null&&this.view.enabled){let c=(this.right-this.left)/this.view.fullWidth/this.zoom,u=(this.top-this.bottom)/this.view.fullHeight/this.zoom;r+=c*this.view.offsetX,a=r+c*this.view.width,o-=u*this.view.offsetY,l=o-u*this.view.height}this.projectionMatrix.makeOrthographic(r,a,o,l,this.near,this.far,this.coordinateSystem,this.reversedDepth),this.projectionMatrixInverse.copy(this.projectionMatrix).invert()}toJSON(e){let t=super.toJSON(e);return t.object.zoom=this.zoom,t.object.left=this.left,t.object.right=this.right,t.object.top=this.top,t.object.bottom=this.bottom,t.object.near=this.near,t.object.far=this.far,this.view!==null&&(t.object.view=Object.assign({},this.view)),t}},Qc=class extends ta{constructor(){super(new sa(-5,5,5,-5,.5,500)),this.isDirectionalLightShadow=!0}},ns=class extends ea{constructor(e,t){super(e,t),this.isDirectionalLight=!0,this.type="DirectionalLight",this.position.copy(Zt.DEFAULT_UP),this.updateMatrix(),this.target=new Zt,this.shadow=new Qc}dispose(){super.dispose(),this.shadow.dispose()}copy(e,t){return super.copy(e,t),this.target=e.target.clone(),this.shadow=e.shadow.clone(),this}toJSON(e){let t=super.toJSON(e);return t.object.shadow=this.shadow.toJSON(),t.object.target=this.target.uuid,t}};var Is=-90,ks=1,Ks=class extends Zt{constructor(e,t,n){super(),this.type="CubeCamera",this.renderTarget=n,this.coordinateSystem=null,this.activeMipmapLevel=0;let s=new Gt(Is,ks,e,t);s.layers=this.layers,this.add(s);let r=new Gt(Is,ks,e,t);r.layers=this.layers,this.add(r);let a=new Gt(Is,ks,e,t);a.layers=this.layers,this.add(a);let o=new Gt(Is,ks,e,t);o.layers=this.layers,this.add(o);let l=new Gt(Is,ks,e,t);l.layers=this.layers,this.add(l);let c=new Gt(Is,ks,e,t);c.layers=this.layers,this.add(c)}updateCoordinateSystem(){let e=this.coordinateSystem,t=this.children.concat(),[n,s,r,a,o,l]=t;for(let c of t)this.remove(c);if(e===xn)n.up.set(0,1,0),n.lookAt(1,0,0),s.up.set(0,1,0),s.lookAt(-1,0,0),r.up.set(0,0,-1),r.lookAt(0,1,0),a.up.set(0,0,1),a.lookAt(0,-1,0),o.up.set(0,1,0),o.lookAt(0,0,1),l.up.set(0,1,0),l.lookAt(0,0,-1);else if(e===Us)n.up.set(0,-1,0),n.lookAt(-1,0,0),s.up.set(0,-1,0),s.lookAt(1,0,0),r.up.set(0,0,1),r.lookAt(0,1,0),a.up.set(0,0,-1),a.lookAt(0,-1,0),o.up.set(0,-1,0),o.lookAt(0,0,1),l.up.set(0,-1,0),l.lookAt(0,0,-1);else throw new Error("THREE.CubeCamera.updateCoordinateSystem(): Invalid coordinate system: "+e);for(let c of t)this.add(c),c.updateMatrixWorld()}update(e,t){this.parent===null&&this.updateMatrixWorld();let{renderTarget:n,activeMipmapLevel:s}=this;this.coordinateSystem!==e.coordinateSystem&&(this.coordinateSystem=e.coordinateSystem,this.updateCoordinateSystem());let[r,a,o,l,c,u]=this.children,h=e.getRenderTarget(),d=e.getActiveCubeFace(),f=e.getActiveMipmapLevel(),g=e.xr.enabled;e.xr.enabled=!1;let y=n.texture.mipmapsAutoUpdate;n.texture.mipmapsAutoUpdate=!1;let m=!1;e.isWebGLRenderer===!0?m=e.state.buffers.depth.getReversed():m=e.reversedDepthBuffer,e.setRenderTarget(n,0,s),m&&e.autoClear===!1&&e.clearDepth(),e.render(t,r),e.setRenderTarget(n,1,s),m&&e.autoClear===!1&&e.clearDepth(),e.render(t,a),e.setRenderTarget(n,2,s),m&&e.autoClear===!1&&e.clearDepth(),e.render(t,o),e.setRenderTarget(n,3,s),m&&e.autoClear===!1&&e.clearDepth(),e.render(t,l),e.setRenderTarget(n,4,s),m&&e.autoClear===!1&&e.clearDepth(),e.render(t,c),n.texture.mipmapsAutoUpdate=y,e.setRenderTarget(n,5,s),m&&e.autoClear===!1&&e.clearDepth(),e.render(t,u),e.setRenderTarget(h,d,f),e.xr.enabled=g,n.texture.needsPMREMUpdate=!0}},el=class extends Gt{constructor(e=[]){super(),this.isArrayCamera=!0,this.isMultiViewCamera=!1,this.cameras=e,this.perCameraFrustumCulled=!1}};var ku="\\[\\]\\.:\\/",Tm=new RegExp("["+ku+"]","g"),Lu="[^"+ku+"]",wm="[^"+ku.replace("\\.","")+"]",Am=/((?:WC+[\/:])*)/.source.replace("WC",Lu),Rm=/(WCOD+)?/.source.replace("WCOD",wm),Cm=/(?:\.(WC+)(?:\[(.+)\])?)?/.source.replace("WC",Lu),Pm=/\.(WC+)(?:\[(.+)\])?/.source.replace("WC",Lu),Im=new RegExp("^"+Am+Rm+Cm+Pm+"$"),km=["material","materials","bones","map"],yo=["__proto__","constructor","prototype"],eu=class{constructor(e,t,n){let s=n||Et.parseTrackName(t);this._targetGroup=e,this._bindings=e.subscribe_(t,s)}getValue(e,t){this.bind();let n=this._targetGroup.nCachedObjects_,s=this._bindings[n];s!==void 0&&s.getValue(e,t)}setValue(e,t){let n=this._bindings;for(let s=this._targetGroup.nCachedObjects_,r=n.length;s!==r;++s)n[s].setValue(e,t)}bind(){let e=this._bindings;for(let t=this._targetGroup.nCachedObjects_,n=e.length;t!==n;++t)e[t].bind()}unbind(){let e=this._bindings;for(let t=this._targetGroup.nCachedObjects_,n=e.length;t!==n;++t)e[t].unbind()}},Et=class i{constructor(e,t,n){this.path=t,this.parsedPath=n||i.parseTrackName(t),this.node=i.findNode(e,this.parsedPath.nodeName),this.rootNode=e,this.getValue=this._getValue_unbound,this.setValue=this._setValue_unbound}static create(e,t,n){return e&&e.isAnimationObjectGroup?new i.Composite(e,t,n):new i(e,t,n)}static sanitizeNodeName(e){return e.replace(/\s/g,"_").replace(Tm,"")}static parseTrackName(e){let t=Im.exec(e);if(t===null)throw new Error("THREE.PropertyBinding: Cannot parse trackName: "+e);let n={nodeName:t[2],objectName:t[3],objectIndex:t[4],propertyName:t[5],propertyIndex:t[6]},s=n.nodeName&&n.nodeName.lastIndexOf(".");if(s!==void 0&&s!==-1){let r=n.nodeName.substring(s+1);km.indexOf(r)!==-1&&(n.nodeName=n.nodeName.substring(0,s),n.objectName=r)}if(n.propertyName===null||n.propertyName.length===0)throw new Error("THREE.PropertyBinding: can not parse propertyName from trackName: "+e);return n}static findNode(e,t){if(t===void 0||t===""||t==="."||t===-1||t===e.name||t===e.uuid)return e;if(e.skeleton){let n=e.skeleton.getBoneByName(t);if(n!==void 0)return n}if(e.children){let n=function(r){for(let a=0;a<r.length;a++){let o=r[a];if(o.name===t||o.uuid===t)return o;let l=n(o.children);if(l)return l}return null},s=n(e.children);if(s)return s}return null}_getValue_unavailable(){}_setValue_unavailable(){}_getValue_direct(e,t){e[t]=this.targetObject[this.propertyName]}_getValue_array(e,t){let n=this.resolvedProperty;for(let s=0,r=n.length;s!==r;++s)e[t++]=n[s]}_getValue_arrayElement(e,t){e[t]=this.resolvedProperty[this.propertyIndex]}_getValue_toArray(e,t){this.resolvedProperty.toArray(e,t)}_setValue_direct(e,t){this.targetObject[this.propertyName]=e[t]}_setValue_direct_setNeedsUpdate(e,t){this.targetObject[this.propertyName]=e[t],this.targetObject.needsUpdate=!0}_setValue_direct_setMatrixWorldNeedsUpdate(e,t){this.targetObject[this.propertyName]=e[t],this.targetObject.matrixWorldNeedsUpdate=!0}_setValue_array(e,t){let n=this.resolvedProperty;for(let s=0,r=n.length;s!==r;++s)n[s]=e[t++]}_setValue_array_setNeedsUpdate(e,t){let n=this.resolvedProperty;for(let s=0,r=n.length;s!==r;++s)n[s]=e[t++];this.targetObject.needsUpdate=!0}_setValue_array_setMatrixWorldNeedsUpdate(e,t){let n=this.resolvedProperty;for(let s=0,r=n.length;s!==r;++s)n[s]=e[t++];this.targetObject.matrixWorldNeedsUpdate=!0}_setValue_arrayElement(e,t){this.resolvedProperty[this.propertyIndex]=e[t]}_setValue_arrayElement_setNeedsUpdate(e,t){this.resolvedProperty[this.propertyIndex]=e[t],this.targetObject.needsUpdate=!0}_setValue_arrayElement_setMatrixWorldNeedsUpdate(e,t){this.resolvedProperty[this.propertyIndex]=e[t],this.targetObject.matrixWorldNeedsUpdate=!0}_setValue_fromArray(e,t){this.resolvedProperty.fromArray(e,t)}_setValue_fromArray_setNeedsUpdate(e,t){this.resolvedProperty.fromArray(e,t),this.targetObject.needsUpdate=!0}_setValue_fromArray_setMatrixWorldNeedsUpdate(e,t){this.resolvedProperty.fromArray(e,t),this.targetObject.matrixWorldNeedsUpdate=!0}_getValue_unbound(e,t){this.bind(),this.getValue(e,t)}_setValue_unbound(e,t){this.bind(),this.setValue(e,t)}bind(){let e=this.node,t=this.parsedPath,n=t.objectName,s=t.propertyName,r=t.propertyIndex;if(e||(e=i.findNode(this.rootNode,t.nodeName),this.node=e),this.getValue=this._getValue_unavailable,this.setValue=this._setValue_unavailable,!e){Ge("PropertyBinding: No target node found for track: "+this.path+".");return}if(yo.includes(n)||yo.includes(t.objectIndex)||yo.includes(s)||yo.includes(r)){Fe("PropertyBinding: Can not bind to unsafe property for track: "+this.path+".");return}if(n){let c=t.objectIndex;switch(n){case"materials":if(!e.material){Fe("PropertyBinding: Can not bind to material as node does not have a material.",this);return}if(!e.material.materials){Fe("PropertyBinding: Can not bind to material.materials as node.material does not have a materials array.",this);return}e=e.material.materials;break;case"bones":if(!e.skeleton){Fe("PropertyBinding: Can not bind to bones as node does not have a skeleton.",this);return}e=e.skeleton.bones;for(let u=0;u<e.length;u++)if(e[u].name===c){c=u;break}break;case"map":if("map"in e){e=e.map;break}if(!e.material){Fe("PropertyBinding: Can not bind to material as node does not have a material.",this);return}if(!e.material.map){Fe("PropertyBinding: Can not bind to material.map as node.material does not have a map.",this);return}e=e.material.map;break;default:if(e[n]===void 0){Fe("PropertyBinding: Can not bind to objectName of node undefined.",this);return}e=e[n]}if(c!==void 0){if(e[c]===void 0){Fe("PropertyBinding: Trying to bind to objectIndex of objectName, but is undefined.",this,e);return}e=e[c]}}let a=e[s];if(a===void 0){let c=t.nodeName;Fe("PropertyBinding: Trying to update property for track: "+c+"."+s+" but it wasn't found.",e);return}let o=this.Versioning.None;this.targetObject=e,e.isMaterial===!0?o=this.Versioning.NeedsUpdate:e.isObject3D===!0&&(o=this.Versioning.MatrixWorldNeedsUpdate);let l=this.BindingType.Direct;if(r!==void 0){if(s==="morphTargetInfluences"){if(!e.geometry){Fe("PropertyBinding: Can not bind to morphTargetInfluences because node does not have a geometry.",this);return}if(!e.geometry.morphAttributes){Fe("PropertyBinding: Can not bind to morphTargetInfluences because node does not have a geometry.morphAttributes.",this);return}e.morphTargetDictionary[r]!==void 0&&(r=e.morphTargetDictionary[r])}if(a[r]===void 0){Fe("PropertyBinding: Trying to update property index for track: "+this.path+" but it wasn't found.",e);return}l=this.BindingType.ArrayElement,this.resolvedProperty=a,this.propertyIndex=r}else a.fromArray!==void 0&&a.toArray!==void 0?(l=this.BindingType.HasFromToArray,this.resolvedProperty=a):Array.isArray(a)?(l=this.BindingType.EntireArray,this.resolvedProperty=a):this.propertyName=s;this.getValue=this.GetterByBindingType[l],this.setValue=this.SetterByBindingTypeAndVersioning[l][o]}unbind(){this.node=null,this.getValue=this._getValue_unbound,this.setValue=this._setValue_unbound}};Et.Composite=eu;Et.prototype.BindingType={Direct:0,EntireArray:1,ArrayElement:2,HasFromToArray:3};Et.prototype.Versioning={None:0,NeedsUpdate:1,MatrixWorldNeedsUpdate:2};Et.prototype.GetterByBindingType=[Et.prototype._getValue_direct,Et.prototype._getValue_array,Et.prototype._getValue_arrayElement,Et.prototype._getValue_toArray];Et.prototype.SetterByBindingTypeAndVersioning=[[Et.prototype._setValue_direct,Et.prototype._setValue_direct_setNeedsUpdate,Et.prototype._setValue_direct_setMatrixWorldNeedsUpdate],[Et.prototype._setValue_array,Et.prototype._setValue_array_setNeedsUpdate,Et.prototype._setValue_array_setMatrixWorldNeedsUpdate],[Et.prototype._setValue_arrayElement,Et.prototype._setValue_arrayElement_setNeedsUpdate,Et.prototype._setValue_arrayElement_setMatrixWorldNeedsUpdate],[Et.prototype._setValue_fromArray,Et.prototype._setValue_fromArray_setNeedsUpdate,Et.prototype._setValue_fromArray_setMatrixWorldNeedsUpdate]];var A_=new Float32Array(1);var gd=new gt,ra=class{constructor(e,t,n=0,s=1/0){this.ray=new Fr(e,t),this.near=n,this.far=s,this.camera=null,this.layers=new Bs,this.params={Mesh:{},Line:{threshold:1},LOD:{},Points:{threshold:1},Sprite:{}}}set(e,t){this.ray.set(e,t)}setFromCamera(e,t){t.isPerspectiveCamera?(this.ray.origin.setFromMatrixPosition(t.matrixWorld),this.ray.direction.set(e.x,e.y,.5).unproject(t).sub(this.ray.origin).normalize(),this.camera=t):t.isOrthographicCamera?(this.ray.origin.set(e.x,e.y,t.projectionMatrix.elements[14]).unproject(t),this.ray.direction.set(0,0,-1).transformDirection(t.matrixWorld),this.camera=t):Fe("Raycaster: Unsupported camera type: "+t.type)}setFromXRController(e){return gd.identity().extractRotation(e.matrixWorld),this.ray.origin.setFromMatrixPosition(e.matrixWorld),this.ray.direction.set(0,0,-1).applyMatrix4(gd),this}intersectObject(e,t=!0,n=[]){return tu(e,this,n,t),n.sort(yd),n}intersectObjects(e,t=!0,n=[]){for(let s=0,r=e.length;s<r;s++)tu(e[s],this,n,t);return n.sort(yd),n}};function yd(i,e){return i.distance-e.distance}function tu(i,e,t,n){let s=!0;if(i.layers.test(e.layers)&&i.raycast(e,t)===!1&&(s=!1),s===!0&&n===!0){let r=i.children;for(let a=0,o=r.length;a<o;a++)tu(r[a],e,t,!0)}}var Bu=class Bu{constructor(e,t,n,s){this.elements=[1,0,0,1],e!==void 0&&this.set(e,t,n,s)}identity(){return this.set(1,0,0,1),this}fromArray(e,t=0){for(let n=0;n<4;n++)this.elements[n]=e[n+t];return this}set(e,t,n,s){let r=this.elements;return r[0]=e,r[2]=t,r[1]=n,r[3]=s,this}};Bu.prototype.isMatrix2=!0;var nu=Bu;function Nu(i,e,t,n){let s=Lm(n);switch(t){case Mu:return i*e;case Eu:return i*e/s.components*s.byteLength;case ol:return i*e/s.components*s.byteLength;case Ui:return i*e*2/s.components*s.byteLength;case ll:return i*e*2/s.components*s.byteLength;case Su:return i*e*3/s.components*s.byteLength;case Dn:return i*e*4/s.components*s.byteLength;case cl:return i*e*4/s.components*s.byteLength;case oa:case la:return Math.floor((i+3)/4)*Math.floor((e+3)/4)*8;case ca:case ua:return Math.floor((i+3)/4)*Math.floor((e+3)/4)*16;case hl:case fl:return Math.max(i,16)*Math.max(e,8)/4;case ul:case dl:return Math.max(i,8)*Math.max(e,8)/2;case pl:case ml:case yl:case vl:return Math.floor((i+3)/4)*Math.floor((e+3)/4)*8;case gl:case ha:case xl:return Math.floor((i+3)/4)*Math.floor((e+3)/4)*16;case _l:return Math.floor((i+3)/4)*Math.floor((e+3)/4)*16;case bl:return Math.floor((i+4)/5)*Math.floor((e+3)/4)*16;case Ml:return Math.floor((i+4)/5)*Math.floor((e+4)/5)*16;case Sl:return Math.floor((i+5)/6)*Math.floor((e+4)/5)*16;case El:return Math.floor((i+5)/6)*Math.floor((e+5)/6)*16;case Tl:return Math.floor((i+7)/8)*Math.floor((e+4)/5)*16;case wl:return Math.floor((i+7)/8)*Math.floor((e+5)/6)*16;case Al:return Math.floor((i+7)/8)*Math.floor((e+7)/8)*16;case Rl:return Math.floor((i+9)/10)*Math.floor((e+4)/5)*16;case Cl:return Math.floor((i+9)/10)*Math.floor((e+5)/6)*16;case Pl:return Math.floor((i+9)/10)*Math.floor((e+7)/8)*16;case Il:return Math.floor((i+9)/10)*Math.floor((e+9)/10)*16;case kl:return Math.floor((i+11)/12)*Math.floor((e+9)/10)*16;case Ll:return Math.floor((i+11)/12)*Math.floor((e+11)/12)*16;case Nl:case Dl:case Ul:return Math.ceil(i/4)*Math.ceil(e/4)*16;case Ol:case Fl:return Math.ceil(i/4)*Math.ceil(e/4)*8;case da:case Bl:return Math.ceil(i/4)*Math.ceil(e/4)*16}throw new Error(`Unable to determine texture byte length for ${t} format.`)}function Lm(i){switch(i){case un:case vu:return{byteLength:1,components:1};case $s:case xu:case Nn:return{byteLength:2,components:1};case rl:case al:return{byteLength:2,components:4};case Ln:case sl:case bn:return{byteLength:4,components:1};case _u:case bu:return{byteLength:4,components:3}}throw new Error(`THREE.TextureUtils: Unknown texture type ${i}.`)}typeof __THREE_DEVTOOLS__<"u"&&__THREE_DEVTOOLS__.dispatchEvent(new CustomEvent("register",{detail:{revision:"188"}}));typeof window<"u"&&(window.__THREE__?Ge("WARNING: Multiple instances of Three.js being imported."):window.__THREE__="188");function Lf(){let i=null,e=!1,t=null,n=null;function s(r,a){n=i.requestAnimationFrame(s),t(r,a)}return{start:function(){e!==!0&&t!==null&&i!==null&&(n=i.requestAnimationFrame(s),e=!0)},stop:function(){i!==null&&i.cancelAnimationFrame(n),e=!1},setAnimationLoop:function(r){t=r},setContext:function(r){i=r}}}function Dm(i){let e=new WeakMap;function t(l,c){let u=l.array,h=l.usage,d=u.byteLength,f=i.createBuffer();i.bindBuffer(c,f),i.bufferData(c,u,h),l.onUploadCallback();let g;if(u instanceof Float32Array)g=i.FLOAT;else if(typeof Float16Array<"u"&&u instanceof Float16Array)g=i.HALF_FLOAT;else if(u instanceof Uint16Array)g=i.UNSIGNED_SHORT;else if(u instanceof Int16Array)g=i.SHORT;else if(u instanceof Uint32Array)g=i.UNSIGNED_INT;else if(u instanceof Int32Array)g=i.INT;else if(u instanceof Int8Array)g=i.BYTE;else if(u instanceof Uint8Array)g=i.UNSIGNED_BYTE;else if(u instanceof Uint8ClampedArray)g=i.UNSIGNED_BYTE;else throw new Error("THREE.WebGLAttributes: Unsupported buffer data format: "+u);return{buffer:f,type:g,bytesPerElement:u.BYTES_PER_ELEMENT,version:l.version,size:d}}function n(l,c,u){let h=c.array,d=c.updateRanges;if(i.bindBuffer(u,l),d.length===0)i.bufferSubData(u,0,h);else{d.sort(s);let f=0;for(let g=1;g<d.length;g++){let y=d[f],m=d[g];m.start<=y.start+y.count+1?y.count=Math.max(y.count,m.start+m.count-y.start):(++f,d[f]=m)}d.length=f+1;for(let g=0,y=d.length;g<y;g++){let m=d[g];i.bufferSubData(u,m.start*h.BYTES_PER_ELEMENT,h,m.start,m.count)}c.clearUpdateRanges()}c.onUploadCallback()}function s(l,c){return l.start-c.start}function r(l){return l.isInterleavedBufferAttribute&&(l=l.data),e.get(l)}function a(l){l.isInterleavedBufferAttribute&&(l=l.data);let c=e.get(l);c&&(i.deleteBuffer(c.buffer),e.delete(l))}function o(l,c){if(l.isInterleavedBufferAttribute&&(l=l.data),l.isGLBufferAttribute){let h=e.get(l);(!h||h.version<l.version)&&e.set(l,{buffer:l.buffer,type:l.type,bytesPerElement:l.elementSize,version:l.version});return}let u=e.get(l);if(u===void 0)e.set(l,t(l,c));else if(u.version<l.version){if(u.size!==l.array.byteLength)throw new Error("THREE.WebGLAttributes: The size of the buffer attribute's array buffer does not match the original size. Resizing buffer attributes is not supported.");n(u.buffer,l,c),u.version=l.version}}return{get:r,remove:a,update:o}}var Um=`#ifdef USE_ALPHAHASH
	if ( diffuseColor.a < getAlphaHashThreshold( vPosition ) ) discard;
#endif`,Om=`#ifdef USE_ALPHAHASH
	const float ALPHA_HASH_SCALE = 0.05;
	float hash2D( vec2 value ) {
		return fract( 1.0e4 * sin( 17.0 * value.x + 0.1 * value.y ) * ( 0.1 + abs( sin( 13.0 * value.y + value.x ) ) ) );
	}
	float hash3D( vec3 value ) {
		return hash2D( vec2( hash2D( value.xy ), value.z ) );
	}
	float getAlphaHashThreshold( vec3 position ) {
		float maxDeriv = max(
			length( dFdx( position.xyz ) ),
			length( dFdy( position.xyz ) )
		);
		float pixScale = 1.0 / ( ALPHA_HASH_SCALE * maxDeriv );
		vec2 pixScales = vec2(
			exp2( floor( log2( pixScale ) ) ),
			exp2( ceil( log2( pixScale ) ) )
		);
		vec2 alpha = vec2(
			hash3D( floor( pixScales.x * position.xyz ) ),
			hash3D( floor( pixScales.y * position.xyz ) )
		);
		float lerpFactor = fract( log2( pixScale ) );
		float x = ( 1.0 - lerpFactor ) * alpha.x + lerpFactor * alpha.y;
		float a = min( lerpFactor, 1.0 - lerpFactor );
		vec3 cases = vec3(
			x * x / ( 2.0 * a * ( 1.0 - a ) ),
			( x - 0.5 * a ) / ( 1.0 - a ),
			1.0 - ( ( 1.0 - x ) * ( 1.0 - x ) / ( 2.0 * a * ( 1.0 - a ) ) )
		);
		float threshold = ( x < ( 1.0 - a ) )
			? ( ( x < a ) ? cases.x : cases.y )
			: cases.z;
		return clamp( threshold , 1.0e-6, 1.0 );
	}
#endif`,Fm=`#ifdef USE_ALPHAMAP
	diffuseColor.a *= texture2D( alphaMap, vAlphaMapUv ).g;
#endif`,Bm=`#ifdef USE_ALPHAMAP
	uniform sampler2D alphaMap;
#endif`,zm=`#ifdef USE_ALPHATEST
	#ifdef ALPHA_TO_COVERAGE
	diffuseColor.a = smoothstep( alphaTest, alphaTest + fwidth( diffuseColor.a ), diffuseColor.a );
	if ( diffuseColor.a == 0.0 ) discard;
	#else
	if ( diffuseColor.a < alphaTest ) discard;
	#endif
#endif`,Hm=`#ifdef USE_ALPHATEST
	uniform float alphaTest;
#endif`,Gm=`#ifdef USE_AOMAP
	float ambientOcclusion = ( texture2D( aoMap, vAoMapUv ).r - 1.0 ) * aoMapIntensity + 1.0;
	#if defined( STANDARD )
		reflectedLight.indirectDiffuse *= computeMultiBounceOcclusion( ambientOcclusion, material.diffuseContribution );
	#else
		reflectedLight.indirectDiffuse *= ambientOcclusion;
	#endif
	#if defined( USE_CLEARCOAT ) 
		clearcoatSpecularIndirect *= computeSpecularOcclusion( saturate( dot( geometryClearcoatNormal, geometryViewDir ) ), ambientOcclusion, material.clearcoatRoughness );
	#endif
	#if defined( USE_SHEEN ) 
		sheenSpecularIndirect *= ambientOcclusion;
	#endif
	#if defined( STANDARD )
		float dotNV = saturate( dot( geometryNormal, geometryViewDir ) );
		float specularOcclusion = computeSpecularOcclusion( dotNV, ambientOcclusion, material.roughness );
		reflectedLight.indirectSpecular *= computeMultiBounceOcclusion( specularOcclusion, material.specularColorBlended );
	#endif
#endif`,Vm=`#ifdef USE_AOMAP
	uniform sampler2D aoMap;
	uniform float aoMapIntensity;
#endif`,Wm=`#ifdef USE_BATCHING
	#if ! defined( GL_ANGLE_multi_draw )
	#define gl_DrawID _gl_DrawID
	uniform int _gl_DrawID;
	#endif
	uniform highp sampler2D batchingTexture;
	uniform highp usampler2D batchingIdTexture;
	mat4 getBatchingMatrix( const in float i ) {
		int size = textureSize( batchingTexture, 0 ).x;
		int j = int( i ) * 4;
		int x = j % size;
		int y = j / size;
		vec4 v1 = texelFetch( batchingTexture, ivec2( x, y ), 0 );
		vec4 v2 = texelFetch( batchingTexture, ivec2( x + 1, y ), 0 );
		vec4 v3 = texelFetch( batchingTexture, ivec2( x + 2, y ), 0 );
		vec4 v4 = texelFetch( batchingTexture, ivec2( x + 3, y ), 0 );
		return mat4( v1, v2, v3, v4 );
	}
	float getIndirectIndex( const in int i ) {
		int size = textureSize( batchingIdTexture, 0 ).x;
		int x = i % size;
		int y = i / size;
		return float( texelFetch( batchingIdTexture, ivec2( x, y ), 0 ).r );
	}
#endif
#ifdef USE_BATCHING_COLOR
	uniform sampler2D batchingColorTexture;
	vec4 getBatchingColor( const in float i ) {
		int size = textureSize( batchingColorTexture, 0 ).x;
		int j = int( i );
		int x = j % size;
		int y = j / size;
		return texelFetch( batchingColorTexture, ivec2( x, y ), 0 );
	}
#endif`,Xm=`#ifdef USE_BATCHING
	mat4 batchingMatrix = getBatchingMatrix( getIndirectIndex( gl_DrawID ) );
#endif`,Km=`vec3 transformed = vec3( position );
#ifdef USE_ALPHAHASH
	vPosition = vec3( position );
#endif`,qm=`vec3 objectNormal = vec3( normal );
#ifdef USE_TANGENT
	vec3 objectTangent = vec3( tangent.xyz );
#endif`,Ym=`float G_BlinnPhong_Implicit( ) {
	return 0.25;
}
float D_BlinnPhong( const in float shininess, const in float dotNH ) {
	return RECIPROCAL_PI * ( shininess * 0.5 + 1.0 ) * pow( dotNH, shininess );
}
vec3 BRDF_BlinnPhong( const in vec3 lightDir, const in vec3 viewDir, const in vec3 normal, const in vec3 specularColor, const in float shininess ) {
	vec3 halfDir = normalize( lightDir + viewDir );
	float dotNH = saturate( dot( normal, halfDir ) );
	float dotVH = saturate( dot( viewDir, halfDir ) );
	vec3 F = F_Schlick( specularColor, 1.0, dotVH );
	float G = G_BlinnPhong_Implicit( );
	float D = D_BlinnPhong( shininess, dotNH );
	return F * ( G * D );
} // validated`,$m=`#ifdef USE_IRIDESCENCE
	const mat3 XYZ_TO_REC709 = mat3(
		 3.2404542, -0.9692660,  0.0556434,
		-1.5371385,  1.8760108, -0.2040259,
		-0.4985314,  0.0415560,  1.0572252
	);
	vec3 Fresnel0ToIor( vec3 fresnel0 ) {
		vec3 sqrtF0 = sqrt( fresnel0 );
		return ( vec3( 1.0 ) + sqrtF0 ) / ( vec3( 1.0 ) - sqrtF0 );
	}
	vec3 IorToFresnel0( vec3 transmittedIor, float incidentIor ) {
		return pow2( ( transmittedIor - vec3( incidentIor ) ) / ( transmittedIor + vec3( incidentIor ) ) );
	}
	float IorToFresnel0( float transmittedIor, float incidentIor ) {
		return pow2( ( transmittedIor - incidentIor ) / ( transmittedIor + incidentIor ));
	}
	vec3 evalSensitivity( float OPD, vec3 shift ) {
		float phase = 2.0 * PI * OPD * 1.0e-9;
		vec3 val = vec3( 5.4856e-13, 4.4201e-13, 5.2481e-13 );
		vec3 pos = vec3( 1.6810e+06, 1.7953e+06, 2.2084e+06 );
		vec3 var = vec3( 4.3278e+09, 9.3046e+09, 6.6121e+09 );
		vec3 xyz = val * sqrt( 2.0 * PI * var ) * cos( pos * phase + shift ) * exp( - pow2( phase ) * var );
		xyz.x += 9.7470e-14 * sqrt( 2.0 * PI * 4.5282e+09 ) * cos( 2.2399e+06 * phase + shift[ 0 ] ) * exp( - 4.5282e+09 * pow2( phase ) );
		xyz /= 1.0685e-7;
		vec3 rgb = XYZ_TO_REC709 * xyz;
		return rgb;
	}
	vec3 evalIridescence( float outsideIOR, float eta2, float cosTheta1, float thinFilmThickness, vec3 baseF0 ) {
		vec3 I;
		float iridescenceIOR = mix( outsideIOR, eta2, smoothstep( 0.0, 0.03, thinFilmThickness ) );
		float sinTheta2Sq = pow2( outsideIOR / iridescenceIOR ) * ( 1.0 - pow2( cosTheta1 ) );
		float cosTheta2Sq = 1.0 - sinTheta2Sq;
		if ( cosTheta2Sq < 0.0 ) {
			return vec3( 1.0 );
		}
		float cosTheta2 = sqrt( cosTheta2Sq );
		float R0 = IorToFresnel0( iridescenceIOR, outsideIOR );
		float R12 = F_Schlick( R0, 1.0, cosTheta1 );
		float T121 = 1.0 - R12;
		float phi12 = 0.0;
		if ( iridescenceIOR < outsideIOR ) phi12 = PI;
		float phi21 = PI - phi12;
		vec3 baseIOR = Fresnel0ToIor( clamp( baseF0, 0.0, 0.9999 ) );		vec3 R1 = IorToFresnel0( baseIOR, iridescenceIOR );
		vec3 R23 = F_Schlick( R1, 1.0, cosTheta2 );
		vec3 phi23 = vec3( 0.0 );
		if ( baseIOR[ 0 ] < iridescenceIOR ) phi23[ 0 ] = PI;
		if ( baseIOR[ 1 ] < iridescenceIOR ) phi23[ 1 ] = PI;
		if ( baseIOR[ 2 ] < iridescenceIOR ) phi23[ 2 ] = PI;
		float OPD = 2.0 * iridescenceIOR * thinFilmThickness * cosTheta2;
		vec3 phi = vec3( phi21 ) + phi23;
		vec3 R123 = clamp( R12 * R23, 1e-5, 0.9999 );
		vec3 r123 = sqrt( R123 );
		vec3 Rs = pow2( T121 ) * R23 / ( vec3( 1.0 ) - R123 );
		vec3 C0 = R12 + Rs;
		I = C0;
		vec3 Cm = Rs - T121;
		for ( int m = 1; m <= 2; ++ m ) {
			Cm *= r123;
			vec3 Sm = 2.0 * evalSensitivity( float( m ) * OPD, float( m ) * phi );
			I += Cm * Sm;
		}
		return max( I, vec3( 0.0 ) );
	}
#endif`,Zm=`#ifdef USE_BUMPMAP
	uniform sampler2D bumpMap;
	uniform float bumpScale;
	vec2 dHdxy_fwd() {
		vec2 dSTdx = dFdx( vBumpMapUv );
		vec2 dSTdy = dFdy( vBumpMapUv );
		float Hll = bumpScale * texture2D( bumpMap, vBumpMapUv ).x;
		float dBx = bumpScale * texture2D( bumpMap, vBumpMapUv + dSTdx ).x - Hll;
		float dBy = bumpScale * texture2D( bumpMap, vBumpMapUv + dSTdy ).x - Hll;
		return vec2( dBx, dBy );
	}
	vec3 perturbNormalArb( vec3 surf_pos, vec3 surf_norm, vec2 dHdxy, float faceDirection ) {
		vec3 vSigmaX = normalize( dFdx( surf_pos.xyz ) );
		vec3 vSigmaY = normalize( dFdy( surf_pos.xyz ) );
		vec3 vN = surf_norm;
		vec3 R1 = cross( vSigmaY, vN );
		vec3 R2 = cross( vN, vSigmaX );
		float fDet = dot( vSigmaX, R1 ) * faceDirection;
		vec3 vGrad = sign( fDet ) * ( dHdxy.x * R1 + dHdxy.y * R2 );
		return normalize( abs( fDet ) * surf_norm - vGrad );
	}
#endif`,Jm=`#if NUM_CLIPPING_PLANES > 0
	vec4 plane;
	#ifdef ALPHA_TO_COVERAGE
		float distanceToPlane, distanceGradient;
		float clipOpacity = 1.0;
		#pragma unroll_loop_start
		for ( int i = 0; i < UNION_CLIPPING_PLANES; i ++ ) {
			plane = clippingPlanes[ i ];
			distanceToPlane = - dot( vClipPosition, plane.xyz ) + plane.w;
			distanceGradient = fwidth( distanceToPlane ) / 2.0;
			clipOpacity *= smoothstep( - distanceGradient, distanceGradient, distanceToPlane );
			if ( clipOpacity == 0.0 ) discard;
		}
		#pragma unroll_loop_end
		#if UNION_CLIPPING_PLANES < NUM_CLIPPING_PLANES
			float unionClipOpacity = 1.0;
			#pragma unroll_loop_start
			for ( int i = UNION_CLIPPING_PLANES; i < NUM_CLIPPING_PLANES; i ++ ) {
				plane = clippingPlanes[ i ];
				distanceToPlane = - dot( vClipPosition, plane.xyz ) + plane.w;
				distanceGradient = fwidth( distanceToPlane ) / 2.0;
				unionClipOpacity *= 1.0 - smoothstep( - distanceGradient, distanceGradient, distanceToPlane );
			}
			#pragma unroll_loop_end
			clipOpacity *= 1.0 - unionClipOpacity;
		#endif
		diffuseColor.a *= clipOpacity;
		if ( diffuseColor.a == 0.0 ) discard;
	#else
		#pragma unroll_loop_start
		for ( int i = 0; i < UNION_CLIPPING_PLANES; i ++ ) {
			plane = clippingPlanes[ i ];
			if ( dot( vClipPosition, plane.xyz ) > plane.w ) discard;
		}
		#pragma unroll_loop_end
		#if UNION_CLIPPING_PLANES < NUM_CLIPPING_PLANES
			bool clipped = true;
			#pragma unroll_loop_start
			for ( int i = UNION_CLIPPING_PLANES; i < NUM_CLIPPING_PLANES; i ++ ) {
				plane = clippingPlanes[ i ];
				clipped = ( dot( vClipPosition, plane.xyz ) > plane.w ) && clipped;
			}
			#pragma unroll_loop_end
			if ( clipped ) discard;
		#endif
	#endif
#endif`,jm=`#if NUM_CLIPPING_PLANES > 0
	varying vec3 vClipPosition;
	uniform vec4 clippingPlanes[ NUM_CLIPPING_PLANES ];
#endif`,Qm=`#if NUM_CLIPPING_PLANES > 0
	varying vec3 vClipPosition;
#endif`,e0=`#if NUM_CLIPPING_PLANES > 0
	vClipPosition = - mvPosition.xyz;
#endif`,t0=`#if defined( USE_COLOR ) || defined( USE_COLOR_ALPHA )
	diffuseColor *= vColor;
#endif`,n0=`#if defined( USE_COLOR ) || defined( USE_COLOR_ALPHA )
	varying vec4 vColor;
#endif`,i0=`#if defined( USE_COLOR ) || defined( USE_COLOR_ALPHA ) || defined( USE_INSTANCING_COLOR ) || defined( USE_BATCHING_COLOR )
	varying vec4 vColor;
#endif`,s0=`#if defined( USE_COLOR ) || defined( USE_COLOR_ALPHA ) || defined( USE_INSTANCING_COLOR ) || defined( USE_BATCHING_COLOR )
	vColor = vec4( 1.0 );
#endif
#ifdef USE_COLOR_ALPHA
	vColor *= color;
#elif defined( USE_COLOR )
	vColor.rgb *= color;
#endif
#ifdef USE_INSTANCING_COLOR
	vColor.rgb *= instanceColor.rgb;
#endif
#ifdef USE_BATCHING_COLOR
	vColor *= getBatchingColor( getIndirectIndex( gl_DrawID ) );
#endif`,r0=`#define PI 3.141592653589793
#define PI2 6.283185307179586
#define PI_HALF 1.5707963267948966
#define RECIPROCAL_PI 0.3183098861837907
#define RECIPROCAL_PI2 0.15915494309189535
#define EPSILON 1e-6
#ifndef saturate
#define saturate( a ) clamp( a, 0.0, 1.0 )
#endif
#define whiteComplement( a ) ( 1.0 - saturate( a ) )
float pow2( const in float x ) { return x*x; }
vec3 pow2( const in vec3 x ) { return x*x; }
float pow3( const in float x ) { return x*x*x; }
float pow4( const in float x ) { float x2 = x*x; return x2*x2; }
float max3( const in vec3 v ) { return max( max( v.x, v.y ), v.z ); }
float average( const in vec3 v ) { return dot( v, vec3( 0.3333333 ) ); }
highp float rand( const in vec2 uv ) {
	const highp float a = 12.9898, b = 78.233, c = 43758.5453;
	highp float dt = dot( uv.xy, vec2( a,b ) ), sn = mod( dt, PI );
	return fract( sin( sn ) * c );
}
#ifdef HIGH_PRECISION
	float precisionSafeLength( vec3 v ) { return length( v ); }
#else
	float precisionSafeLength( vec3 v ) {
		float maxComponent = max3( abs( v ) );
		return length( v / maxComponent ) * maxComponent;
	}
#endif
struct IncidentLight {
	vec3 color;
	vec3 direction;
	bool visible;
};
struct ReflectedLight {
	vec3 directDiffuse;
	vec3 directSpecular;
	vec3 indirectDiffuse;
	vec3 indirectSpecular;
};
#ifdef USE_ALPHAHASH
	varying vec3 vPosition;
#endif
vec3 transformDirection( in vec3 dir, in mat4 matrix ) {
	return normalize( ( matrix * vec4( dir, 0.0 ) ).xyz );
}
#define inverseTransformDirection transformDirectionByInverseViewMatrix
vec3 transformNormalByInverseViewMatrix( in vec3 normal, in mat4 viewMatrix ) {
	return normalize( ( vec4( normal, 0.0 ) * viewMatrix ).xyz );
}
vec3 transformDirectionByInverseViewMatrix( in vec3 dir, in mat4 viewMatrix ) {
	return normalize( ( vec4( dir, 0.0 ) * viewMatrix ).xyz );
}
bool isPerspectiveMatrix( mat4 m ) {
	return m[ 2 ][ 3 ] == - 1.0;
}
vec2 equirectUv( in vec3 dir ) {
	float u = atan( dir.z, dir.x ) * RECIPROCAL_PI2 + 0.5;
	float v = asin( clamp( dir.y, - 1.0, 1.0 ) ) * RECIPROCAL_PI + 0.5;
	return vec2( u, v );
}
vec3 BRDF_Lambert( const in vec3 diffuseColor ) {
	return RECIPROCAL_PI * diffuseColor;
}
vec3 F_Schlick( const in vec3 f0, const in float f90, const in float dotVH ) {
	float fresnel = exp2( ( - 5.55473 * dotVH - 6.98316 ) * dotVH );
	return f0 * ( 1.0 - fresnel ) + ( f90 * fresnel );
}
float F_Schlick( const in float f0, const in float f90, const in float dotVH ) {
	float fresnel = exp2( ( - 5.55473 * dotVH - 6.98316 ) * dotVH );
	return f0 * ( 1.0 - fresnel ) + ( f90 * fresnel );
} // validated`,a0=`vec3 transformedNormal = objectNormal;
#ifdef USE_TANGENT
	vec3 transformedTangent = objectTangent;
#endif
#ifdef USE_BATCHING
	mat3 bm = mat3( batchingMatrix );
	transformedNormal /= vec3( dot( bm[ 0 ], bm[ 0 ] ), dot( bm[ 1 ], bm[ 1 ] ), dot( bm[ 2 ], bm[ 2 ] ) );
	transformedNormal = bm * transformedNormal;
	#ifdef USE_TANGENT
		transformedTangent = bm * transformedTangent;
	#endif
#endif
#ifdef USE_INSTANCING
	mat3 im = mat3( instanceMatrix );
	transformedNormal /= vec3( dot( im[ 0 ], im[ 0 ] ), dot( im[ 1 ], im[ 1 ] ), dot( im[ 2 ], im[ 2 ] ) );
	transformedNormal = im * transformedNormal;
	#ifdef USE_TANGENT
		transformedTangent = im * transformedTangent;
	#endif
#endif
transformedNormal = normalMatrix * transformedNormal;
#ifdef FLIP_SIDED
	transformedNormal = - transformedNormal;
#endif
#ifdef USE_TANGENT
	transformedTangent = ( modelViewMatrix * vec4( transformedTangent, 0.0 ) ).xyz;
#endif`,o0=`#ifdef USE_DISPLACEMENTMAP
	uniform sampler2D displacementMap;
	uniform float displacementScale;
	uniform float displacementBias;
#endif`,l0=`#ifdef USE_DISPLACEMENTMAP
	transformed += normalize( objectNormal ) * ( texture2D( displacementMap, vDisplacementMapUv ).x * displacementScale + displacementBias );
#endif`,c0=`#ifdef USE_EMISSIVEMAP
	vec4 emissiveColor = texture2D( emissiveMap, vEmissiveMapUv );
	#ifdef DECODE_VIDEO_TEXTURE_EMISSIVE
		emissiveColor = sRGBTransferEOTF( emissiveColor );
	#endif
	totalEmissiveRadiance *= emissiveColor.rgb;
#endif`,u0=`#ifdef USE_EMISSIVEMAP
	uniform sampler2D emissiveMap;
#endif`,h0="gl_FragColor = linearToOutputTexel( gl_FragColor );",d0=`vec4 LinearTransferOETF( in vec4 value ) {
	return value;
}
vec4 sRGBTransferEOTF( in vec4 value ) {
	return vec4( mix( pow( value.rgb * 0.9478672986 + vec3( 0.0521327014 ), vec3( 2.4 ) ), value.rgb * 0.0773993808, vec3( lessThanEqual( value.rgb, vec3( 0.04045 ) ) ) ), value.a );
}
vec4 sRGBTransferOETF( in vec4 value ) {
	return vec4( mix( pow( value.rgb, vec3( 0.41666 ) ) * 1.055 - vec3( 0.055 ), value.rgb * 12.92, vec3( lessThanEqual( value.rgb, vec3( 0.0031308 ) ) ) ), value.a );
}`,f0=`#ifdef USE_ENVMAP
	#ifdef ENV_WORLDPOS
		vec3 cameraToFrag;
		if ( isOrthographic ) {
			cameraToFrag = normalize( vec3( - viewMatrix[ 0 ][ 2 ], - viewMatrix[ 1 ][ 2 ], - viewMatrix[ 2 ][ 2 ] ) );
		} else {
			cameraToFrag = normalize( vWorldPosition - cameraPosition );
		}
		vec3 worldNormal = transformNormalByInverseViewMatrix( normal, viewMatrix );
		#ifdef ENVMAP_MODE_REFLECTION
			vec3 reflectVec = reflect( cameraToFrag, worldNormal );
		#else
			vec3 reflectVec = refract( cameraToFrag, worldNormal, refractionRatio );
		#endif
	#else
		vec3 reflectVec = vReflect;
	#endif
	#ifdef ENVMAP_TYPE_CUBE
		vec4 envColor = textureCube( envMap, envMapRotation * reflectVec );
		#ifdef ENVMAP_BLENDING_MULTIPLY
			outgoingLight = mix( outgoingLight, outgoingLight * envColor.xyz, specularStrength * reflectivity );
		#elif defined( ENVMAP_BLENDING_MIX )
			outgoingLight = mix( outgoingLight, envColor.xyz, specularStrength * reflectivity );
		#elif defined( ENVMAP_BLENDING_ADD )
			outgoingLight += envColor.xyz * specularStrength * reflectivity;
		#endif
	#endif
#endif`,p0=`#ifdef USE_ENVMAP
	uniform float envMapIntensity;
	uniform mat3 envMapRotation;
	uniform samplerCube envMap;
	#ifdef ENVMAP_TYPE_PMREM
		float roughnessToMip( const in float roughness ) {
			float r = clamp( roughness, 0.0, 1.0 );
			return ENVMAP_MAX_LOD * r * ( 2.0 - r );
		}
	#endif
#endif`,m0=`#ifdef USE_ENVMAP
	uniform float reflectivity;
	#if defined( USE_BUMPMAP ) || defined( USE_NORMALMAP ) || defined( PHONG ) || defined( LAMBERT )
		#define ENV_WORLDPOS
	#endif
	#ifdef ENV_WORLDPOS
		varying vec3 vWorldPosition;
		uniform float refractionRatio;
	#else
		varying vec3 vReflect;
	#endif
#endif`,g0=`#ifdef USE_ENVMAP
	#if defined( USE_BUMPMAP ) || defined( USE_NORMALMAP ) || defined( PHONG ) || defined( LAMBERT )
		#define ENV_WORLDPOS
	#endif
	#ifdef ENV_WORLDPOS
		
		varying vec3 vWorldPosition;
	#else
		varying vec3 vReflect;
		uniform float refractionRatio;
	#endif
#endif`,y0=`#ifdef USE_ENVMAP
	#ifdef ENV_WORLDPOS
		vWorldPosition = worldPosition.xyz;
	#else
		vec3 cameraToVertex;
		if ( isOrthographic ) {
			cameraToVertex = normalize( vec3( - viewMatrix[ 0 ][ 2 ], - viewMatrix[ 1 ][ 2 ], - viewMatrix[ 2 ][ 2 ] ) );
		} else {
			cameraToVertex = normalize( worldPosition.xyz - cameraPosition );
		}
		vec3 worldNormal = transformNormalByInverseViewMatrix( transformedNormal, viewMatrix );
		#ifdef ENVMAP_MODE_REFLECTION
			vReflect = reflect( cameraToVertex, worldNormal );
		#else
			vReflect = refract( cameraToVertex, worldNormal, refractionRatio );
		#endif
	#endif
#endif`,v0=`#ifdef USE_FOG
	vFogDepth = - mvPosition.z;
#endif`,x0=`#ifdef USE_FOG
	varying float vFogDepth;
#endif`,_0=`#ifdef USE_FOG
	#ifdef FOG_EXP2
		float fogFactor = 1.0 - exp( - fogDensity * fogDensity * vFogDepth * vFogDepth );
	#else
		float fogFactor = smoothstep( fogNear, fogFar, vFogDepth );
	#endif
	gl_FragColor.rgb = mix( gl_FragColor.rgb, fogColor, fogFactor );
#endif`,b0=`#ifdef USE_FOG
	uniform vec3 fogColor;
	varying float vFogDepth;
	#ifdef FOG_EXP2
		uniform float fogDensity;
	#else
		uniform float fogNear;
		uniform float fogFar;
	#endif
#endif`,M0=`#ifdef USE_GRADIENTMAP
	uniform sampler2D gradientMap;
#endif
vec3 getGradientIrradiance( vec3 normal, vec3 lightDirection ) {
	float dotNL = dot( normal, lightDirection );
	vec2 coord = vec2( dotNL * 0.5 + 0.5, 0.0 );
	#ifdef USE_GRADIENTMAP
		return vec3( textureLod( gradientMap, coord, 0.0 ).r );
	#else
		vec2 fw = fwidth( coord ) * 0.5;
		return mix( vec3( 0.7 ), vec3( 1.0 ), smoothstep( 0.7 - fw.x, 0.7 + fw.x, coord.x ) );
	#endif
}`,S0=`#ifdef USE_LIGHTMAP
	uniform sampler2D lightMap;
	uniform float lightMapIntensity;
#endif`,E0=`LambertMaterial material;
material.diffuseColor = diffuseColor.rgb;
material.specularStrength = specularStrength;`,T0=`varying vec3 vViewPosition;
struct LambertMaterial {
	vec3 diffuseColor;
	float specularStrength;
};
void RE_Direct_Lambert( const in IncidentLight directLight, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in LambertMaterial material, inout ReflectedLight reflectedLight ) {
	float dotNL = saturate( dot( geometryNormal, directLight.direction ) );
	vec3 irradiance = dotNL * directLight.color;
	reflectedLight.directDiffuse += irradiance * BRDF_Lambert( material.diffuseColor );
}
void RE_IndirectDiffuse_Lambert( const in vec3 irradiance, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in LambertMaterial material, inout ReflectedLight reflectedLight ) {
	reflectedLight.indirectDiffuse += irradiance * BRDF_Lambert( material.diffuseColor );
}
#define RE_Direct				RE_Direct_Lambert
#define RE_IndirectDiffuse		RE_IndirectDiffuse_Lambert`,w0=`uniform bool receiveShadow;
uniform vec3 ambientLightColor;
vec3 getAmbientLightIrradiance( const in vec3 ambientLightColor ) {
	vec3 irradiance = ambientLightColor;
	return irradiance;
}
float getDistanceAttenuation( const in float lightDistance, const in float cutoffDistance, const in float decayExponent ) {
	float distanceFalloff = 1.0 / max( pow( lightDistance, decayExponent ), 0.01 );
	if ( cutoffDistance > 0.0 ) {
		distanceFalloff *= pow2( saturate( 1.0 - pow4( lightDistance / cutoffDistance ) ) );
	}
	return distanceFalloff;
}
float getSpotAttenuation( const in float coneCosine, const in float penumbraCosine, const in float angleCosine ) {
	return smoothstep( coneCosine, penumbraCosine, angleCosine );
}
#if NUM_SUN_LIGHTS > 0
	struct SunLight {
		vec3 direction;
		vec3 color;
	};
	uniform SunLight sunLights[ NUM_SUN_LIGHTS ];
	void getSunLightInfo( const in SunLight sunLight, out IncidentLight light ) {
		light.color = sunLight.color;
		light.direction = sunLight.direction;
		light.visible = true;
	}
#endif
#if NUM_DIR_LIGHTS > 0
	struct DirectionalLight {
		vec3 direction;
		vec3 color;
	};
	uniform DirectionalLight directionalLights[ NUM_DIR_LIGHTS ];
	void getDirectionalLightInfo( const in DirectionalLight directionalLight, out IncidentLight light ) {
		light.color = directionalLight.color;
		light.direction = directionalLight.direction;
		light.visible = true;
	}
#endif
#if NUM_POINT_LIGHTS > 0
	struct PointLight {
		vec3 position;
		vec3 color;
		float distance;
		float decay;
	};
	uniform PointLight pointLights[ NUM_POINT_LIGHTS ];
	void getPointLightInfo( const in PointLight pointLight, const in vec3 geometryPosition, out IncidentLight light ) {
		vec3 lVector = pointLight.position - geometryPosition;
		light.direction = normalize( lVector );
		float lightDistance = length( lVector );
		light.color = pointLight.color;
		light.color *= getDistanceAttenuation( lightDistance, pointLight.distance, pointLight.decay );
		light.visible = ( light.color != vec3( 0.0 ) );
	}
#endif
#if NUM_SPOT_LIGHTS > 0
	struct SpotLight {
		vec3 position;
		vec3 direction;
		vec3 color;
		float distance;
		float decay;
		float coneCos;
		float penumbraCos;
	};
	uniform SpotLight spotLights[ NUM_SPOT_LIGHTS ];
	void getSpotLightInfo( const in SpotLight spotLight, const in vec3 geometryPosition, out IncidentLight light ) {
		vec3 lVector = spotLight.position - geometryPosition;
		light.direction = normalize( lVector );
		float angleCos = dot( light.direction, spotLight.direction );
		float spotAttenuation = getSpotAttenuation( spotLight.coneCos, spotLight.penumbraCos, angleCos );
		if ( spotAttenuation > 0.0 ) {
			float lightDistance = length( lVector );
			light.color = spotLight.color * spotAttenuation;
			light.color *= getDistanceAttenuation( lightDistance, spotLight.distance, spotLight.decay );
			light.visible = ( light.color != vec3( 0.0 ) );
		} else {
			light.color = vec3( 0.0 );
			light.visible = false;
		}
	}
#endif
#if NUM_RECT_AREA_LIGHTS > 0
	struct RectAreaLight {
		vec3 color;
		vec3 position;
		vec3 halfWidth;
		vec3 halfHeight;
	};
	uniform sampler2D ltc_1;	uniform sampler2D ltc_2;
	uniform RectAreaLight rectAreaLights[ NUM_RECT_AREA_LIGHTS ];
#endif
#if NUM_HEMI_LIGHTS > 0
	struct HemisphereLight {
		vec3 direction;
		vec3 skyColor;
		vec3 groundColor;
	};
	uniform HemisphereLight hemisphereLights[ NUM_HEMI_LIGHTS ];
	vec3 getHemisphereLightIrradiance( const in HemisphereLight hemiLight, const in vec3 normal ) {
		float dotNL = dot( normal, hemiLight.direction );
		float hemiDiffuseWeight = 0.5 * dotNL + 0.5;
		vec3 irradiance = mix( hemiLight.groundColor, hemiLight.skyColor, hemiDiffuseWeight );
		return irradiance;
	}
	vec3 getHemisphereLightRadiance( const in HemisphereLight hemiLight, const in vec3 radianceVec, const in float roughness ) {
		float alpha = pow2( roughness );
		float t = 2.0 * alpha / ( 1.0 + alpha );
		float dotRL = dot( radianceVec, hemiLight.direction );
		float pixelHalfWidth = 0.5 * length( vec2( dFdx( dotRL ), dFdy( dotRL ) ) );
		float lobeWidth2 = pow2( t ) * ( 1.0 - pow2( dotRL ) );
		float upper = sqrt( pow2( dotRL + pixelHalfWidth ) + lobeWidth2 );
		float lower = sqrt( pow2( dotRL - pixelHalfWidth ) + lobeWidth2 );
		float hemiSpecularWeight = saturate( dotRL / max( upper + lower, 2e-4 ) + 0.5 );
		return mix( hemiLight.groundColor, hemiLight.skyColor, hemiSpecularWeight ) * RECIPROCAL_PI;
	}
#endif
vec3 getIndirectLightRadiance( const in vec3 lookupVec, const in vec3 lookupNormal, const in float roughness ) {
	vec3 radiance = getAmbientLightIrradiance( ambientLightColor ) * RECIPROCAL_PI;
	#if ( NUM_HEMI_LIGHTS > 0 )
		vec3 radianceVec = normalize( mix( lookupVec, lookupNormal, pow4( roughness ) ) );
		#pragma unroll_loop_start
		for ( int i = 0; i < NUM_HEMI_LIGHTS; i ++ ) {
			radiance += getHemisphereLightRadiance( hemisphereLights[ i ], radianceVec, roughness );
		}
		#pragma unroll_loop_end
	#endif
	return radiance;
}
#include <lightprobes_pars_fragment>`,A0=`#ifdef USE_ANISOTROPY
	vec3 getAnisotropyBentNormal( const in vec3 viewDir, const in vec3 normal, const in float roughness, const in vec3 bitangent, const in float anisotropy ) {
		vec3 bentNormal = cross( bitangent, viewDir );
		bentNormal = normalize( cross( bentNormal, bitangent ) );
		return normalize( mix( bentNormal, normal, pow2( pow2( 1.0 - anisotropy * ( 1.0 - roughness ) ) ) ) );
	}
#endif
#ifdef USE_ENVMAP
	vec3 getIBLIrradiance( const in vec3 normal ) {
		#ifdef ENVMAP_TYPE_PMREM
			vec3 worldNormal = transformNormalByInverseViewMatrix( normal, viewMatrix );
			vec4 envMapColor = textureLod( envMap, envMapRotation * worldNormal, ENVMAP_MAX_LOD );
			return PI * envMapColor.rgb * envMapIntensity;
		#else
			return vec3( 0.0 );
		#endif
	}
	vec3 getIBLRadiance( const in vec3 viewDir, const in vec3 normal, const in float roughness ) {
		#ifdef ENVMAP_TYPE_PMREM
			vec3 reflectVec = reflect( - viewDir, normal );
			reflectVec = normalize( mix( reflectVec, normal, pow4( roughness ) ) );
			reflectVec = transformDirectionByInverseViewMatrix( reflectVec, viewMatrix );
			vec4 envMapColor = textureLod( envMap, envMapRotation * reflectVec, roughnessToMip( roughness ) );
			return envMapColor.rgb * envMapIntensity;
		#else
			return vec3( 0.0 );
		#endif
	}
	#ifdef USE_RETROREFLECTION
		vec3 getIBLRetroRadiance( const in vec3 viewDir, const in vec3 normal, const in float roughness ) {
			#ifdef ENVMAP_TYPE_PMREM
				vec3 retroVec = normalize( mix( viewDir, normal, pow4( roughness ) ) );
				retroVec = transformDirectionByInverseViewMatrix( retroVec, viewMatrix );
				vec4 envMapColor = textureLod( envMap, envMapRotation * retroVec, roughnessToMip( roughness ) );
				return envMapColor.rgb * envMapIntensity;
			#else
				return vec3( 0.0 );
			#endif
		}
	#endif
	#ifdef USE_ANISOTROPY
		vec3 getIBLAnisotropyRadiance( const in vec3 viewDir, const in vec3 normal, const in float roughness, const in vec3 bitangent, const in float anisotropy ) {
			#ifdef ENVMAP_TYPE_PMREM
				return getIBLRadiance( viewDir, getAnisotropyBentNormal( viewDir, normal, roughness, bitangent, anisotropy ), roughness );
			#else
				return vec3( 0.0 );
			#endif
		}
		#ifdef USE_RETROREFLECTION
			vec3 getIBLAnisotropyRetroRadiance( const in vec3 viewDir, const in vec3 normal, const in float roughness, const in vec3 bitangent, const in float anisotropy ) {
				#ifdef ENVMAP_TYPE_PMREM
					return getIBLRetroRadiance( viewDir, getAnisotropyBentNormal( viewDir, normal, roughness, bitangent, anisotropy ), roughness );
				#else
					return vec3( 0.0 );
				#endif
			}
		#endif
	#endif
#endif`,R0=`ToonMaterial material;
material.diffuseColor = diffuseColor.rgb;`,C0=`varying vec3 vViewPosition;
struct ToonMaterial {
	vec3 diffuseColor;
};
void RE_Direct_Toon( const in IncidentLight directLight, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in ToonMaterial material, inout ReflectedLight reflectedLight ) {
	vec3 irradiance = getGradientIrradiance( geometryNormal, directLight.direction ) * directLight.color;
	reflectedLight.directDiffuse += irradiance * BRDF_Lambert( material.diffuseColor );
}
void RE_IndirectDiffuse_Toon( const in vec3 irradiance, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in ToonMaterial material, inout ReflectedLight reflectedLight ) {
	reflectedLight.indirectDiffuse += irradiance * BRDF_Lambert( material.diffuseColor );
}
#define RE_Direct				RE_Direct_Toon
#define RE_IndirectDiffuse		RE_IndirectDiffuse_Toon`,P0=`BlinnPhongMaterial material;
material.diffuseColor = diffuseColor.rgb;
material.specularColor = specular;
material.specularShininess = shininess;
material.specularStrength = specularStrength;`,I0=`varying vec3 vViewPosition;
struct BlinnPhongMaterial {
	vec3 diffuseColor;
	vec3 specularColor;
	float specularShininess;
	float specularStrength;
};
void RE_Direct_BlinnPhong( const in IncidentLight directLight, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in BlinnPhongMaterial material, inout ReflectedLight reflectedLight ) {
	float dotNL = saturate( dot( geometryNormal, directLight.direction ) );
	vec3 irradiance = dotNL * directLight.color;
	reflectedLight.directDiffuse += irradiance * BRDF_Lambert( material.diffuseColor );
	reflectedLight.directSpecular += irradiance * BRDF_BlinnPhong( directLight.direction, geometryViewDir, geometryNormal, material.specularColor, material.specularShininess ) * material.specularStrength;
}
void RE_IndirectDiffuse_BlinnPhong( const in vec3 irradiance, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in BlinnPhongMaterial material, inout ReflectedLight reflectedLight ) {
	reflectedLight.indirectDiffuse += irradiance * BRDF_Lambert( material.diffuseColor );
}
#define RE_Direct				RE_Direct_BlinnPhong
#define RE_IndirectDiffuse		RE_IndirectDiffuse_BlinnPhong`,k0=`PhysicalMaterial material;
material.diffuseColor = diffuseColor.rgb;
material.diffuseContribution = diffuseColor.rgb * ( 1.0 - metalnessFactor );
material.metalness = metalnessFactor;
vec3 dxy = max( abs( dFdx( nonPerturbedNormal ) ), abs( dFdy( nonPerturbedNormal ) ) );
float geometryRoughness = max( max( dxy.x, dxy.y ), dxy.z );
material.roughness = max( roughnessFactor, 0.045 );
material.roughness += geometryRoughness;
material.roughness = min( material.roughness, 1.0 );
#ifdef USE_DIFFUSE_ROUGHNESS
	float diffuseRoughnessFactor = diffuseRoughness;
	#ifdef USE_DIFFUSE_ROUGHNESSMAP
		diffuseRoughnessFactor *= texture2D( diffuseRoughnessMap, vDiffuseRoughnessMapUv ).r;
	#endif
	material.diffuseRoughness = saturate( diffuseRoughnessFactor );
#endif
#ifdef IOR
	material.ior = ior;
	#ifdef USE_SPECULAR
		float specularIntensityFactor = specularIntensity;
		vec3 specularColorFactor = specularColor;
		#ifdef USE_SPECULAR_COLORMAP
			specularColorFactor *= texture2D( specularColorMap, vSpecularColorMapUv ).rgb;
		#endif
		#ifdef USE_SPECULAR_INTENSITYMAP
			specularIntensityFactor *= texture2D( specularIntensityMap, vSpecularIntensityMapUv ).a;
		#endif
		material.specularF90 = mix( specularIntensityFactor, 1.0, metalnessFactor );
	#else
		float specularIntensityFactor = 1.0;
		vec3 specularColorFactor = vec3( 1.0 );
		material.specularF90 = 1.0;
	#endif
	material.specularColor = min( pow2( ( material.ior - 1.0 ) / ( material.ior + 1.0 ) ) * specularColorFactor, vec3( 1.0 ) ) * specularIntensityFactor;
	material.specularColorBlended = mix( material.specularColor, diffuseColor.rgb, metalnessFactor );
#else
	material.specularColor = vec3( 0.04 );
	material.specularColorBlended = mix( material.specularColor, diffuseColor.rgb, metalnessFactor );
	material.specularF90 = 1.0;
#endif
#ifdef USE_CLEARCOAT
	material.clearcoat = clearcoat;
	material.clearcoatRoughness = clearcoatRoughness;
	material.clearcoatF0 = vec3( 0.04 );
	material.clearcoatF90 = 1.0;
	#ifdef USE_CLEARCOATMAP
		material.clearcoat *= texture2D( clearcoatMap, vClearcoatMapUv ).x;
	#endif
	#ifdef USE_CLEARCOAT_ROUGHNESSMAP
		material.clearcoatRoughness *= texture2D( clearcoatRoughnessMap, vClearcoatRoughnessMapUv ).y;
	#endif
	material.clearcoat = saturate( material.clearcoat );	material.clearcoatRoughness = max( material.clearcoatRoughness, 0.045 );
	material.clearcoatRoughness += geometryRoughness;
	material.clearcoatRoughness = min( material.clearcoatRoughness, 1.0 );
#endif
#ifdef USE_DISPERSION
	material.dispersion = dispersion;
#endif
#ifdef USE_RETROREFLECTION
	material.retroreflectivity = retroreflectivity;
#endif
#ifdef USE_IRIDESCENCE
	material.iridescence = iridescence;
	material.iridescenceIOR = iridescenceIOR;
	#ifdef USE_IRIDESCENCEMAP
		material.iridescence *= texture2D( iridescenceMap, vIridescenceMapUv ).r;
	#endif
	#ifdef USE_IRIDESCENCE_THICKNESSMAP
		material.iridescenceThickness = (iridescenceThicknessMaximum - iridescenceThicknessMinimum) * texture2D( iridescenceThicknessMap, vIridescenceThicknessMapUv ).g + iridescenceThicknessMinimum;
	#else
		material.iridescenceThickness = iridescenceThicknessMaximum;
	#endif
#endif
#ifdef USE_SHEEN
	material.sheenColor = sheenColor;
	#ifdef USE_SHEEN_COLORMAP
		material.sheenColor *= texture2D( sheenColorMap, vSheenColorMapUv ).rgb;
	#endif
	material.sheenRoughness = clamp( sheenRoughness, 0.0001, 1.0 );
	#ifdef USE_SHEEN_ROUGHNESSMAP
		material.sheenRoughness *= texture2D( sheenRoughnessMap, vSheenRoughnessMapUv ).a;
	#endif
#endif
#ifdef USE_ANISOTROPY
	#ifdef USE_ANISOTROPYMAP
		mat2 anisotropyMat = mat2( anisotropyVector.x, anisotropyVector.y, - anisotropyVector.y, anisotropyVector.x );
		vec3 anisotropyPolar = texture2D( anisotropyMap, vAnisotropyMapUv ).rgb;
		vec2 anisotropyV = anisotropyMat * normalize( 2.0 * anisotropyPolar.rg - vec2( 1.0 ) ) * anisotropyPolar.b;
	#else
		vec2 anisotropyV = anisotropyVector;
	#endif
	material.anisotropy = length( anisotropyV );
	if( material.anisotropy == 0.0 ) {
		anisotropyV = vec2( 1.0, 0.0 );
	} else {
		anisotropyV /= material.anisotropy;
		material.anisotropy = saturate( material.anisotropy );
	}
	material.alphaT = mix( pow2( material.roughness ), 1.0, pow2( material.anisotropy ) );
	material.anisotropyT = tbn[ 0 ] * anisotropyV.x + tbn[ 1 ] * anisotropyV.y;
	material.anisotropyB = tbn[ 1 ] * anisotropyV.x - tbn[ 0 ] * anisotropyV.y;
#endif`,L0=`uniform sampler2D dfgLUT;
struct PhysicalMaterial {
	vec3 diffuseColor;
	vec3 diffuseContribution;
	vec3 specularColor;
	vec3 specularColorBlended;
	float roughness;
	float metalness;
	float specularF90;
	float dispersion;
	vec2 dfg;
	vec3 multiScatteringCompensation;
	#ifdef USE_DIFFUSE_ROUGHNESS
		float diffuseRoughness;
	#endif
	#ifdef USE_RETROREFLECTION
		float retroreflectivity;
	#endif
	#ifdef USE_CLEARCOAT
		float clearcoat;
		float clearcoatRoughness;
		vec3 clearcoatF0;
		float clearcoatF90;
	#endif
	#ifdef USE_IRIDESCENCE
		float iridescence;
		float iridescenceIOR;
		float iridescenceThickness;
		vec3 iridescenceFresnel;
		vec3 iridescenceF0Dielectric;
		vec3 iridescenceF0Metallic;
	#endif
	#ifdef USE_SHEEN
		vec3 sheenColor;
		float sheenRoughness;
	#endif
	#ifdef IOR
		float ior;
	#endif
	#ifdef USE_TRANSMISSION
		float transmission;
		float transmissionAlpha;
		float thickness;
		float attenuationDistance;
		vec3 attenuationColor;
	#endif
	#ifdef USE_ANISOTROPY
		float anisotropy;
		float alphaT;
		vec3 anisotropyT;
		vec3 anisotropyB;
	#endif
};
vec3 clearcoatSpecularDirect = vec3( 0.0 );
vec3 clearcoatSpecularIndirect = vec3( 0.0 );
vec3 sheenSpecularDirect = vec3( 0.0 );
vec3 sheenSpecularIndirect = vec3(0.0 );
vec3 Schlick_to_F0( const in vec3 f, const in float f90, const in float dotVH ) {
    float x = clamp( 1.0 - dotVH, 0.0, 1.0 );
    float x2 = x * x;
    float x5 = clamp( x * x2 * x2, 0.0, 0.9999 );
    return ( f - vec3( f90 ) * x5 ) / ( 1.0 - x5 );
}
#ifdef USE_DIFFUSE_ROUGHNESS
	const float EON_EPSILON = 1e-7;
	float FON_DirectionalAlbedo( const in float mu, const in float roughness, const in float A ) {
		float muComp = 1.0 - mu;
		float gOverPi = muComp * ( 0.0571085289 + muComp * ( 0.491881867 + muComp * ( - 0.332181442 + muComp * 0.0714429953 ) ) );
		return A * ( 1.0 + roughness * gOverPi );
	}
	vec3 BRDF_EON( const in vec3 lightDir, const in vec3 viewDir, const in vec3 normal, const in vec3 diffuseColor, const in float roughness ) {
		vec3 rho = saturate( diffuseColor );
		if ( roughness <= EON_EPSILON ) return BRDF_Lambert( rho );
		float dotNL = saturate( dot( normal, lightDir ) );
		float dotNV = saturate( dot( normal, viewDir ) );
		float s = dot( lightDir, viewDir ) - dotNL * dotNV;
		float sOverT = ( s > 0.0 ) ? s / max( max( dotNL, dotNV ), EON_EPSILON ) : s;
		float A = 1.0 / ( 1.0 + ( 0.5 - 2.0 / ( 3.0 * PI ) ) * roughness );
		vec3 singleScatter = rho * RECIPROCAL_PI * A * ( 1.0 + roughness * sOverT );
		float averageAlbedo = A * ( 1.0 + ( 2.0 / 3.0 - 28.0 / ( 15.0 * PI ) ) * roughness );
		float albedoV = FON_DirectionalAlbedo( dotNV, roughness, A );
		float albedoL = FON_DirectionalAlbedo( dotNL, roughness, A );
		vec3 rhoMultiScatter = rho * rho * averageAlbedo / max( vec3( EON_EPSILON ), vec3( 1.0 ) - rho * ( 1.0 - averageAlbedo ) );
		vec3 multiScatter = rhoMultiScatter * RECIPROCAL_PI
			* max( EON_EPSILON, 1.0 - albedoV )
			* max( EON_EPSILON, 1.0 - albedoL )
			/ max( EON_EPSILON, 1.0 - averageAlbedo );
		return singleScatter + multiScatter;
	}
	vec3 EON_DirectionalAlbedo( const in vec3 diffuseColor, const in float roughness, const in float dotNV ) {
		vec3 rho = saturate( diffuseColor );
		if ( roughness <= EON_EPSILON ) return rho;
		float A = 1.0 / ( 1.0 + ( 0.5 - 2.0 / ( 3.0 * PI ) ) * roughness );
		float directionalAlbedo = FON_DirectionalAlbedo( dotNV, roughness, A );
		float averageAlbedo = A * ( 1.0 + ( 2.0 / 3.0 - 28.0 / ( 15.0 * PI ) ) * roughness );
		vec3 rhoMultiScatter = rho * rho * averageAlbedo / max( vec3( EON_EPSILON ), vec3( 1.0 ) - rho * ( 1.0 - averageAlbedo ) );
		return rho * directionalAlbedo + rhoMultiScatter * ( 1.0 - directionalAlbedo );
	}
#endif
float V_GGX_SmithCorrelated( const in float alpha, const in float dotNL, const in float dotNV ) {
	float a2 = pow2( alpha );
	float gv = dotNL * sqrt( a2 + ( 1.0 - a2 ) * pow2( dotNV ) );
	float gl = dotNV * sqrt( a2 + ( 1.0 - a2 ) * pow2( dotNL ) );
	return 0.5 / max( gv + gl, EPSILON );
}
float D_GGX( const in float alpha, const in float dotNH ) {
	float a2 = pow2( alpha );
	float denom = pow2( dotNH ) * ( a2 - 1.0 ) + 1.0;
	return RECIPROCAL_PI * a2 / pow2( denom );
}
#ifdef USE_ANISOTROPY
	float V_GGX_SmithCorrelated_Anisotropic( const in float alphaT, const in float alphaB, const in float dotTV, const in float dotBV, const in float dotTL, const in float dotBL, const in float dotNV, const in float dotNL ) {
		float gv = dotNL * length( vec3( alphaT * dotTV, alphaB * dotBV, dotNV ) );
		float gl = dotNV * length( vec3( alphaT * dotTL, alphaB * dotBL, dotNL ) );
		return 0.5 / max( gv + gl, EPSILON );
	}
	float D_GGX_Anisotropic( const in float alphaT, const in float alphaB, const in float dotNH, const in float dotTH, const in float dotBH ) {
		float a2 = alphaT * alphaB;
		highp vec3 v = vec3( alphaB * dotTH, alphaT * dotBH, a2 * dotNH );
		highp float v2 = dot( v, v );
		float w2 = a2 / v2;
		return RECIPROCAL_PI * a2 * pow2 ( w2 );
	}
#endif
#ifdef USE_CLEARCOAT
	vec3 BRDF_GGX_Clearcoat( const in vec3 lightDir, const in vec3 viewDir, const in vec3 normal, const in PhysicalMaterial material) {
		vec3 f0 = material.clearcoatF0;
		float f90 = material.clearcoatF90;
		float roughness = max( material.clearcoatRoughness, 0.045 );
		float alpha = pow2( roughness );
		vec3 halfDir = normalize( lightDir + viewDir );
		float dotNL = saturate( dot( normal, lightDir ) );
		float dotNV = saturate( dot( normal, viewDir ) );
		float dotNH = saturate( dot( normal, halfDir ) );
		float dotVH = saturate( dot( viewDir, halfDir ) );
		vec3 F = F_Schlick( f0, f90, dotVH );
		float V = V_GGX_SmithCorrelated( alpha, dotNL, dotNV );
		float D = D_GGX( alpha, dotNH );
		return F * ( V * D );
	}
#endif
vec3 BRDF_GGX( const in vec3 lightDir, const in vec3 viewDir, const in vec3 normal, const in PhysicalMaterial material ) {
	vec3 f0 = material.specularColorBlended;
	float f90 = material.specularF90;
	float roughness = max( material.roughness, 0.045 );
	float alpha = pow2( roughness );
	vec3 halfDir = normalize( lightDir + viewDir );
	float dotNL = saturate( dot( normal, lightDir ) );
	float dotNV = saturate( dot( normal, viewDir ) );
	float dotNH = saturate( dot( normal, halfDir ) );
	float dotVH = saturate( dot( viewDir, halfDir ) );
	vec3 F = F_Schlick( f0, f90, dotVH );
	#ifdef USE_IRIDESCENCE
		F = mix( F, material.iridescenceFresnel, material.iridescence );
	#endif
	#ifdef USE_ANISOTROPY
		float dotTL = dot( material.anisotropyT, lightDir );
		float dotTV = dot( material.anisotropyT, viewDir );
		float dotTH = dot( material.anisotropyT, halfDir );
		float dotBL = dot( material.anisotropyB, lightDir );
		float dotBV = dot( material.anisotropyB, viewDir );
		float dotBH = dot( material.anisotropyB, halfDir );
		float alphaT = max( material.alphaT, alpha );
		float V = V_GGX_SmithCorrelated_Anisotropic( alphaT, alpha, dotTV, dotBV, dotTL, dotBL, dotNV, dotNL );
		float D = D_GGX_Anisotropic( alphaT, alpha, dotNH, dotTH, dotBH );
	#else
		float V = V_GGX_SmithCorrelated( alpha, dotNL, dotNV );
		float D = D_GGX( alpha, dotNH );
	#endif
	return F * ( V * D );
}
vec2 LTC_Uv( const in vec3 N, const in vec3 V, const in float roughness ) {
	const float LUT_SIZE = 64.0;
	const float LUT_SCALE = ( LUT_SIZE - 1.0 ) / LUT_SIZE;
	const float LUT_BIAS = 0.5 / LUT_SIZE;
	float dotNV = saturate( dot( N, V ) );
	vec2 uv = vec2( roughness, sqrt( 1.0 - dotNV ) );
	uv = uv * LUT_SCALE + LUT_BIAS;
	return uv;
}
float LTC_ClippedSphereFormFactor( const in vec3 f ) {
	float l = length( f );
	return max( ( l * l + f.z ) / ( l + 1.0 ), 0.0 );
}
vec3 LTC_EdgeVectorFormFactor( const in vec3 v1, const in vec3 v2 ) {
	float x = dot( v1, v2 );
	float y = abs( x );
	float a = 0.8543985 + ( 0.4965155 + 0.0145206 * y ) * y;
	float b = 3.4175940 + ( 4.1616724 + y ) * y;
	float v = a / b;
	float theta_sintheta = ( x > 0.0 ) ? v : 0.5 * inversesqrt( max( 1.0 - x * x, 1e-7 ) ) - v;
	return cross( v1, v2 ) * theta_sintheta;
}
vec3 LTC_Evaluate( const in vec3 N, const in vec3 V, const in vec3 P, const in mat3 mInv, const in vec3 rectCoords[ 4 ] ) {
	vec3 v1 = rectCoords[ 1 ] - rectCoords[ 0 ];
	vec3 v2 = rectCoords[ 3 ] - rectCoords[ 0 ];
	vec3 lightNormal = cross( v1, v2 );
	if( dot( lightNormal, P - rectCoords[ 0 ] ) < 0.0 ) return vec3( 0.0 );
	vec3 T1, T2;
	T1 = normalize( V - N * dot( V, N ) );
	T2 = - cross( N, T1 );
	mat3 mat = mInv * transpose( mat3( T1, T2, N ) );
	vec3 coords[ 4 ];
	coords[ 0 ] = mat * ( rectCoords[ 0 ] - P );
	coords[ 1 ] = mat * ( rectCoords[ 1 ] - P );
	coords[ 2 ] = mat * ( rectCoords[ 2 ] - P );
	coords[ 3 ] = mat * ( rectCoords[ 3 ] - P );
	coords[ 0 ] = normalize( coords[ 0 ] );
	coords[ 1 ] = normalize( coords[ 1 ] );
	coords[ 2 ] = normalize( coords[ 2 ] );
	coords[ 3 ] = normalize( coords[ 3 ] );
	vec3 vectorFormFactor = vec3( 0.0 );
	vectorFormFactor += LTC_EdgeVectorFormFactor( coords[ 0 ], coords[ 1 ] );
	vectorFormFactor += LTC_EdgeVectorFormFactor( coords[ 1 ], coords[ 2 ] );
	vectorFormFactor += LTC_EdgeVectorFormFactor( coords[ 2 ], coords[ 3 ] );
	vectorFormFactor += LTC_EdgeVectorFormFactor( coords[ 3 ], coords[ 0 ] );
	float result = LTC_ClippedSphereFormFactor( vectorFormFactor );
	return vec3( result );
}
#if defined( USE_SHEEN )
float D_Charlie( float roughness, float dotNH ) {
	float alpha = pow2( roughness );
	float invAlpha = 1.0 / alpha;
	float cos2h = dotNH * dotNH;
	float sin2h = max( 1.0 - cos2h, 0.0078125 );
	return ( 2.0 + invAlpha ) * pow( sin2h, invAlpha * 0.5 ) / ( 2.0 * PI );
}
float V_Neubelt( float dotNV, float dotNL ) {
	return saturate( 1.0 / ( 4.0 * ( dotNL + dotNV - dotNL * dotNV ) ) );
}
vec3 BRDF_Sheen( const in vec3 lightDir, const in vec3 viewDir, const in vec3 normal, vec3 sheenColor, const in float sheenRoughness ) {
	vec3 halfDir = normalize( lightDir + viewDir );
	float dotNL = saturate( dot( normal, lightDir ) );
	float dotNV = saturate( dot( normal, viewDir ) );
	float dotNH = saturate( dot( normal, halfDir ) );
	float D = D_Charlie( sheenRoughness, dotNH );
	float V = V_Neubelt( dotNV, dotNL );
	return sheenColor * ( D * V );
}
#endif
float IBLSheenBRDF( const in vec3 normal, const in vec3 viewDir, const in float roughness ) {
	float dotNV = saturate( dot( normal, viewDir ) );
	float r2 = roughness * roughness;
	float rInv = 1.0 / ( roughness + 0.1 );
	float a = -1.9362 + 1.0678 * roughness + 0.4573 * r2 - 0.8469 * rInv;
	float b = -0.6014 + 0.5538 * roughness - 0.4670 * r2 - 0.1255 * rInv;
	float DG = exp( a * dotNV + b );
	return saturate( DG );
}
vec3 EnvironmentBRDF( const in vec3 normal, const in vec3 viewDir, const in vec3 specularColor, const in float specularF90, const in float roughness ) {
	float dotNV = saturate( dot( normal, viewDir ) );
	vec2 fab = textureLod( dfgLUT, vec2( roughness, dotNV ), 0.0 ).rg;
	return specularColor * fab.x + specularF90 * fab.y;
}
#ifdef USE_IRIDESCENCE
void computeMultiscatteringIridescence( const in vec2 fab, const in vec3 specularColor, const in float specularF90, const in float iridescence, const in vec3 iridescenceF0, inout vec3 singleScatter, inout vec3 multiScatter ) {
#else
void computeMultiscattering( const in vec2 fab, const in vec3 specularColor, const in float specularF90, inout vec3 singleScatter, inout vec3 multiScatter ) {
#endif
	#ifdef USE_IRIDESCENCE
		vec3 Fr = mix( specularColor, iridescenceF0, iridescence );
	#else
		vec3 Fr = specularColor;
	#endif
	vec3 FssEss = Fr * fab.x + specularF90 * fab.y;
	float Ess = fab.x + fab.y;
	float Ems = 1.0 - Ess;
	vec3 Favg = Fr + ( 1.0 - Fr ) * 0.047619;	vec3 Fms = FssEss * Favg / ( 1.0 - Ems * Favg );
	singleScatter += FssEss;
	multiScatter += Fms * Ems;
}
#if NUM_RECT_AREA_LIGHTS > 0
	void RE_Direct_RectArea_Physical( const in RectAreaLight rectAreaLight, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in PhysicalMaterial material, inout ReflectedLight reflectedLight ) {
		vec3 normal = geometryNormal;
		vec3 viewDir = geometryViewDir;
		vec3 position = geometryPosition;
		vec3 lightPos = rectAreaLight.position;
		vec3 halfWidth = rectAreaLight.halfWidth;
		vec3 halfHeight = rectAreaLight.halfHeight;
		vec3 lightColor = rectAreaLight.color;
		float roughness = material.roughness;
		vec3 rectCoords[ 4 ];
		rectCoords[ 0 ] = lightPos + halfWidth - halfHeight;		rectCoords[ 1 ] = lightPos - halfWidth - halfHeight;
		rectCoords[ 2 ] = lightPos - halfWidth + halfHeight;
		rectCoords[ 3 ] = lightPos + halfWidth + halfHeight;
		vec2 uv = LTC_Uv( normal, viewDir, roughness );
		vec4 t1 = textureLod( ltc_1, uv, 0.0 );
		vec4 t2 = textureLod( ltc_2, uv, 0.0 );
		mat3 mInv = mat3(
			vec3( t1.x, 0, t1.y ),
			vec3(    0, 1,    0 ),
			vec3( t1.z, 0, t1.w )
		);
		vec3 fresnel = ( material.specularColorBlended * t2.x + ( material.specularF90 - material.specularColorBlended ) * t2.y );
		reflectedLight.directSpecular += lightColor * fresnel * LTC_Evaluate( normal, viewDir, position, mInv, rectCoords );
		reflectedLight.directDiffuse += lightColor * material.diffuseContribution * LTC_Evaluate( normal, viewDir, position, mat3( 1.0 ), rectCoords );
		#ifdef USE_CLEARCOAT
			vec3 Ncc = geometryClearcoatNormal;
			vec2 uvClearcoat = LTC_Uv( Ncc, viewDir, material.clearcoatRoughness );
			vec4 t1Clearcoat = textureLod( ltc_1, uvClearcoat, 0.0 );
			vec4 t2Clearcoat = textureLod( ltc_2, uvClearcoat, 0.0 );
			mat3 mInvClearcoat = mat3(
				vec3( t1Clearcoat.x, 0, t1Clearcoat.y ),
				vec3(             0, 1,             0 ),
				vec3( t1Clearcoat.z, 0, t1Clearcoat.w )
			);
			vec3 fresnelClearcoat = material.clearcoatF0 * t2Clearcoat.x + ( material.clearcoatF90 - material.clearcoatF0 ) * t2Clearcoat.y;
			clearcoatSpecularDirect += lightColor * fresnelClearcoat * LTC_Evaluate( Ncc, viewDir, position, mInvClearcoat, rectCoords );
		#endif
	}
#endif
void RE_Direct_Physical( const in IncidentLight directLight, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in PhysicalMaterial material, inout ReflectedLight reflectedLight ) {
	float dotNL = saturate( dot( geometryNormal, directLight.direction ) );
	vec3 irradiance = dotNL * directLight.color;
	#ifdef USE_CLEARCOAT
		float dotNLcc = saturate( dot( geometryClearcoatNormal, directLight.direction ) );
		vec3 ccIrradiance = dotNLcc * directLight.color;
		clearcoatSpecularDirect += ccIrradiance * BRDF_GGX_Clearcoat( directLight.direction, geometryViewDir, geometryClearcoatNormal, material );
	#endif
	#ifdef USE_SHEEN
 
 		sheenSpecularDirect += irradiance * BRDF_Sheen( directLight.direction, geometryViewDir, geometryNormal, material.sheenColor, material.sheenRoughness );
 
 		float sheenAlbedoV = IBLSheenBRDF( geometryNormal, geometryViewDir, material.sheenRoughness );
 		float sheenAlbedoL = IBLSheenBRDF( geometryNormal, directLight.direction, material.sheenRoughness );
 
 		float sheenEnergyComp = 1.0 - max3( material.sheenColor ) * max( sheenAlbedoV, sheenAlbedoL );
 
 		irradiance *= sheenEnergyComp;
 
 	#endif
	vec3 specularBRDF = BRDF_GGX( directLight.direction, geometryViewDir, geometryNormal, material );
	#ifdef USE_RETROREFLECTION
		vec3 retroViewDir = reflect( - geometryViewDir, geometryNormal );
		vec3 retroSpecularBRDF = BRDF_GGX( directLight.direction, retroViewDir, geometryNormal, material );
		specularBRDF = mix( specularBRDF, retroSpecularBRDF, saturate( material.retroreflectivity ) );
	#endif
	reflectedLight.directSpecular += irradiance * specularBRDF * material.multiScatteringCompensation;
	vec3 halfDir = normalize( directLight.direction + geometryViewDir );
	float dotVH = saturate( dot( geometryViewDir, halfDir ) );
	vec3 F = F_Schlick( material.specularColor, material.specularF90, dotVH );
	#ifdef USE_RETROREFLECTION
		vec3 retroHalfDir = normalize( directLight.direction + retroViewDir );
		float dotRetroVH = saturate( dot( retroViewDir, retroHalfDir ) );
		vec3 retroF = F_Schlick( material.specularColor, material.specularF90, dotRetroVH );
		F = mix( F, retroF, saturate( material.retroreflectivity ) );
	#endif
	#ifdef USE_DIFFUSE_ROUGHNESS
		vec3 diffuseBRDF = BRDF_EON( directLight.direction, geometryViewDir, geometryNormal, material.diffuseColor, material.diffuseRoughness ) * ( 1.0 - material.metalness );
	#else
		vec3 diffuseBRDF = BRDF_Lambert( material.diffuseContribution );
	#endif
	reflectedLight.directDiffuse += irradiance * diffuseBRDF * ( 1.0 - F );
}
void RE_IndirectDiffuse_Physical( const in vec3 irradiance, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in PhysicalMaterial material, inout ReflectedLight reflectedLight ) {
	vec3 singleScattering = vec3( 0.0 );
	vec3 multiScattering = vec3( 0.0 );
	#ifdef USE_IRIDESCENCE
		computeMultiscatteringIridescence( material.dfg, material.specularColor, material.specularF90, material.iridescence, material.iridescenceF0Dielectric, singleScattering, multiScattering );
	#else
		computeMultiscattering( material.dfg, material.specularColor, material.specularF90, singleScattering, multiScattering );
	#endif
	#ifdef USE_DIFFUSE_ROUGHNESS
		float dotNV = saturate( dot( geometryNormal, geometryViewDir ) );
		vec3 diffuseAlbedo = EON_DirectionalAlbedo( material.diffuseColor, material.diffuseRoughness, dotNV ) * ( 1.0 - material.metalness );
		vec3 diffuse = irradiance * RECIPROCAL_PI * diffuseAlbedo * ( 1.0 - singleScattering - multiScattering );
	#else
		vec3 diffuse = irradiance * BRDF_Lambert( material.diffuseContribution ) * ( 1.0 - singleScattering - multiScattering );
	#endif
	#ifdef USE_SHEEN
		float sheenAlbedo = IBLSheenBRDF( geometryNormal, geometryViewDir, material.sheenRoughness );
		sheenSpecularIndirect += irradiance * material.sheenColor * sheenAlbedo * RECIPROCAL_PI;
		float sheenEnergyComp = 1.0 - max3( material.sheenColor ) * sheenAlbedo;
		diffuse *= sheenEnergyComp;
	#endif
	reflectedLight.indirectDiffuse += diffuse;
}
void RE_IndirectSpecular_Physical( const in vec3 radiance, const in vec3 clearcoatRadiance, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in PhysicalMaterial material, inout ReflectedLight reflectedLight) {
	#ifdef USE_CLEARCOAT
		clearcoatSpecularIndirect += clearcoatRadiance * EnvironmentBRDF( geometryClearcoatNormal, geometryViewDir, material.clearcoatF0, material.clearcoatF90, material.clearcoatRoughness );
	#endif
	vec3 singleScatteringDielectric = vec3( 0.0 );
	vec3 multiScatteringDielectric = vec3( 0.0 );
	vec3 singleScatteringMetallic = vec3( 0.0 );
	vec3 multiScatteringMetallic = vec3( 0.0 );
	#ifdef USE_IRIDESCENCE
		computeMultiscatteringIridescence( material.dfg, material.specularColor, material.specularF90, material.iridescence, material.iridescenceF0Dielectric, singleScatteringDielectric, multiScatteringDielectric );
		computeMultiscatteringIridescence( material.dfg, material.diffuseColor, material.specularF90, material.iridescence, material.iridescenceF0Metallic, singleScatteringMetallic, multiScatteringMetallic );
	#else
		computeMultiscattering( material.dfg, material.specularColor, material.specularF90, singleScatteringDielectric, multiScatteringDielectric );
		computeMultiscattering( material.dfg, material.diffuseColor, material.specularF90, singleScatteringMetallic, multiScatteringMetallic );
	#endif
	vec3 singleScattering = mix( singleScatteringDielectric, singleScatteringMetallic, material.metalness );
	vec3 multiScattering = mix( multiScatteringDielectric, multiScatteringMetallic, material.metalness );
	vec3 indirectSpecular = radiance * ( singleScattering + multiScattering );
	#ifdef USE_SHEEN
		float sheenAlbedo = IBLSheenBRDF( geometryNormal, geometryViewDir, material.sheenRoughness );
		float sheenEnergyComp = 1.0 - max3( material.sheenColor ) * sheenAlbedo;
		indirectSpecular *= sheenEnergyComp;
	#endif
	reflectedLight.indirectSpecular += indirectSpecular;
}
#define RE_Direct				RE_Direct_Physical
#define RE_Direct_RectArea		RE_Direct_RectArea_Physical
#define RE_IndirectDiffuse		RE_IndirectDiffuse_Physical
#define RE_IndirectSpecular		RE_IndirectSpecular_Physical
float computeSpecularOcclusion( const in float dotNV, const in float ambientOcclusion, const in float roughness ) {
	return saturate( pow( dotNV + ambientOcclusion, exp2( - 16.0 * roughness - 1.0 ) ) - 1.0 + ambientOcclusion );
}
vec3 computeMultiBounceOcclusion( const in float visibility, const in vec3 albedo ) {
	vec3 a = 2.0404 * albedo - 0.3324;
	vec3 b = - 4.7951 * albedo + 0.6417;
	vec3 c = 2.7552 * albedo + 0.6903;
	return max( vec3( visibility ), ( ( visibility * a + b ) * visibility + c ) * visibility );
}`,N0=`
vec3 geometryPosition = - vViewPosition;
vec3 geometryNormal = normal;
vec3 geometryViewDir = ( isOrthographic ) ? vec3( 0, 0, 1 ) : normalize( vViewPosition );
vec3 geometryClearcoatNormal = vec3( 0.0 );
#ifdef USE_CLEARCOAT
	geometryClearcoatNormal = clearcoatNormal;
#endif
#ifdef USE_IRIDESCENCE
	float dotNVi = saturate( dot( normal, geometryViewDir ) );
	if ( material.iridescenceThickness == 0.0 ) {
		material.iridescence = 0.0;
	} else {
		material.iridescence = saturate( material.iridescence );
	}
	if ( material.iridescence > 0.0 ) {
		vec3 iridescenceFresnelDielectric = evalIridescence( 1.0, material.iridescenceIOR, dotNVi, material.iridescenceThickness, material.specularColor );
		vec3 iridescenceFresnelMetallic = evalIridescence( 1.0, material.iridescenceIOR, dotNVi, material.iridescenceThickness, material.diffuseColor );
		material.iridescenceFresnel = mix( iridescenceFresnelDielectric, iridescenceFresnelMetallic, material.metalness );
		material.iridescenceF0Dielectric = Schlick_to_F0( iridescenceFresnelDielectric, 1.0, dotNVi );
		material.iridescenceF0Metallic = Schlick_to_F0( iridescenceFresnelMetallic, 1.0, dotNVi );
	}
#endif
#ifdef STANDARD
	float dotNVms = saturate( dot( geometryNormal, geometryViewDir ) );
	material.dfg = textureLod( dfgLUT, vec2( material.roughness, dotNVms ), 0.0 ).rg;
	#if ( NUM_SUN_LIGHTS > 0 || NUM_DIR_LIGHTS > 0 || NUM_POINT_LIGHTS > 0 || NUM_SPOT_LIGHTS > 0 )
		float EssMs = material.dfg.x + material.dfg.y;
		material.multiScatteringCompensation = 1.0 + material.specularColorBlended * ( 1.0 / EssMs - 1.0 );
	#endif
#endif
IncidentLight directLight;
#if ( NUM_POINT_LIGHTS > 0 ) && defined( RE_Direct )
	PointLight pointLight;
	#if defined( USE_SHADOWMAP ) && NUM_POINT_LIGHT_SHADOWS > 0
	PointLightShadow pointLightShadow;
	#endif
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_POINT_LIGHTS; i ++ ) {
		pointLight = pointLights[ i ];
		getPointLightInfo( pointLight, geometryPosition, directLight );
		#if defined( USE_SHADOWMAP ) && ( UNROLLED_LOOP_INDEX < NUM_POINT_LIGHT_SHADOWS ) && ( defined( SHADOWMAP_TYPE_PCF ) || defined( SHADOWMAP_TYPE_BASIC ) )
		pointLightShadow = pointLightShadows[ i ];
		directLight.color *= ( directLight.visible && receiveShadow ) ? getPointShadow( pointShadowMap[ i ], pointLightShadow.shadowMapSize, pointLightShadow.shadowIntensity, pointLightShadow.shadowBias, pointLightShadow.shadowRadius, vPointShadowCoord[ i ], pointLightShadow.shadowCameraNear, pointLightShadow.shadowCameraFar ) : 1.0;
		#endif
		RE_Direct( directLight, geometryPosition, geometryNormal, geometryViewDir, geometryClearcoatNormal, material, reflectedLight );
	}
	#pragma unroll_loop_end
#endif
#if ( NUM_SPOT_LIGHTS > 0 ) && defined( RE_Direct )
	SpotLight spotLight;
	vec4 spotColor;
	vec3 spotLightCoord;
	bool inSpotLightMap;
	#if defined( USE_SHADOWMAP ) && NUM_SPOT_LIGHT_SHADOWS > 0
	SpotLightShadow spotLightShadow;
	#endif
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_SPOT_LIGHTS; i ++ ) {
		spotLight = spotLights[ i ];
		getSpotLightInfo( spotLight, geometryPosition, directLight );
		#if ( UNROLLED_LOOP_INDEX < NUM_SPOT_LIGHT_SHADOWS_WITH_MAPS )
		#define SPOT_LIGHT_MAP_INDEX UNROLLED_LOOP_INDEX
		#elif ( UNROLLED_LOOP_INDEX < NUM_SPOT_LIGHT_SHADOWS )
		#define SPOT_LIGHT_MAP_INDEX NUM_SPOT_LIGHT_MAPS
		#else
		#define SPOT_LIGHT_MAP_INDEX ( UNROLLED_LOOP_INDEX - NUM_SPOT_LIGHT_SHADOWS + NUM_SPOT_LIGHT_SHADOWS_WITH_MAPS )
		#endif
		#if ( SPOT_LIGHT_MAP_INDEX < NUM_SPOT_LIGHT_MAPS )
			spotLightCoord = vSpotLightCoord[ i ].xyz / vSpotLightCoord[ i ].w;
			inSpotLightMap = all( lessThan( abs( spotLightCoord * 2. - 1. ), vec3( 1.0 ) ) );
			spotColor = texture2D( spotLightMap[ SPOT_LIGHT_MAP_INDEX ], spotLightCoord.xy );
			directLight.color = inSpotLightMap ? directLight.color * spotColor.rgb : directLight.color;
		#endif
		#undef SPOT_LIGHT_MAP_INDEX
		#if defined( USE_SHADOWMAP ) && ( UNROLLED_LOOP_INDEX < NUM_SPOT_LIGHT_SHADOWS )
		spotLightShadow = spotLightShadows[ i ];
		directLight.color *= ( directLight.visible && receiveShadow ) ? getShadow( spotShadowMap[ i ], spotLightShadow.shadowMapSize, spotLightShadow.shadowIntensity, spotLightShadow.shadowBias, spotLightShadow.shadowRadius, vSpotLightCoord[ i ] ) : 1.0;
		#endif
		RE_Direct( directLight, geometryPosition, geometryNormal, geometryViewDir, geometryClearcoatNormal, material, reflectedLight );
	}
	#pragma unroll_loop_end
#endif
#if ( NUM_SUN_LIGHTS > 0 ) && defined( RE_Direct )
	SunLight sunLight;
	#if defined( USE_SHADOWMAP ) && NUM_SUN_LIGHT_SHADOWS > 0
	SunLightShadow sunLightShadow;
	#endif
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_SUN_LIGHTS; i ++ ) {
		sunLight = sunLights[ i ];
		getSunLightInfo( sunLight, directLight );
		#if defined( USE_SHADOWMAP ) && ( UNROLLED_LOOP_INDEX < NUM_SUN_LIGHT_SHADOWS )
		sunLightShadow = sunLightShadows[ i ];
		directLight.color *= ( directLight.visible && receiveShadow ) ? getSunShadow( sunShadowMap[ i ], sunLightShadow, UNROLLED_LOOP_INDEX ) : 1.0;
		#endif
		RE_Direct( directLight, geometryPosition, geometryNormal, geometryViewDir, geometryClearcoatNormal, material, reflectedLight );
	}
	#pragma unroll_loop_end
#endif
#if ( NUM_DIR_LIGHTS > 0 ) && defined( RE_Direct )
	DirectionalLight directionalLight;
	#if defined( USE_SHADOWMAP ) && NUM_DIR_LIGHT_SHADOWS > 0
	DirectionalLightShadow directionalLightShadow;
	#endif
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_DIR_LIGHTS; i ++ ) {
		directionalLight = directionalLights[ i ];
		getDirectionalLightInfo( directionalLight, directLight );
		#if defined( USE_SHADOWMAP ) && ( UNROLLED_LOOP_INDEX < NUM_DIR_LIGHT_SHADOWS )
		directionalLightShadow = directionalLightShadows[ i ];
		directLight.color *= ( directLight.visible && receiveShadow ) ? getShadow( directionalShadowMap[ i ], directionalLightShadow.shadowMapSize, directionalLightShadow.shadowIntensity, directionalLightShadow.shadowBias, directionalLightShadow.shadowRadius, vDirectionalShadowCoord[ i ] ) : 1.0;
		#endif
		RE_Direct( directLight, geometryPosition, geometryNormal, geometryViewDir, geometryClearcoatNormal, material, reflectedLight );
	}
	#pragma unroll_loop_end
#endif
#if ( NUM_RECT_AREA_LIGHTS > 0 ) && defined( RE_Direct_RectArea )
	RectAreaLight rectAreaLight;
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_RECT_AREA_LIGHTS; i ++ ) {
		rectAreaLight = rectAreaLights[ i ];
		RE_Direct_RectArea( rectAreaLight, geometryPosition, geometryNormal, geometryViewDir, geometryClearcoatNormal, material, reflectedLight );
	}
	#pragma unroll_loop_end
#endif
#if defined( RE_IndirectDiffuse )
	vec3 irradiance = getAmbientLightIrradiance( ambientLightColor );
	#if ( NUM_HEMI_LIGHTS > 0 )
		#pragma unroll_loop_start
		for ( int i = 0; i < NUM_HEMI_LIGHTS; i ++ ) {
			irradiance += getHemisphereLightIrradiance( hemisphereLights[ i ], geometryNormal );
		}
		#pragma unroll_loop_end
	#endif
	#if NUM_LIGHT_PROBE_GRIDS > 0
		vec3 probeWorldPos = ( ( vec4( geometryPosition, 1.0 ) - viewMatrix[ 3 ] ) * viewMatrix ).xyz;
		vec3 probeWorldNormal = transformNormalByInverseViewMatrix( geometryNormal, viewMatrix );
		int probeGrid = - 1;
		#pragma unroll_loop_start
		for ( int i = 0; i < NUM_LIGHT_PROBE_GRIDS; i ++ ) {
			if ( isInsideLightProbeGrid( probeWorldPos, probeWorldNormal, probesMin[ i ], probesMax[ i ], probesResolution[ i ] ) ) probeGrid = UNROLLED_LOOP_INDEX;
		}
		#pragma unroll_loop_end
		#pragma unroll_loop_start
		for ( int i = 0; i < NUM_LIGHT_PROBE_GRIDS; i ++ ) {
			if ( probeGrid == UNROLLED_LOOP_INDEX ) irradiance += getLightProbeGridIrradiance( probesSH[ i ], probesMin[ i ], probesMax[ i ], probesResolution[ i ], probeWorldPos, probeWorldNormal ) * probesIntensity[ i ];
		}
		#pragma unroll_loop_end
	#endif
#endif
#if defined( RE_IndirectSpecular )
	#ifdef USE_ANISOTROPY
		vec3 radianceNormal = getAnisotropyBentNormal( geometryViewDir, geometryNormal, material.roughness, material.anisotropyB, material.anisotropy );
	#else
		vec3 radianceNormal = geometryNormal;
	#endif
	vec3 radiance = getIndirectLightRadiance( reflect( - geometryViewDir, radianceNormal ), radianceNormal, material.roughness );
	#ifdef USE_RETROREFLECTION
		radiance = mix( radiance, getIndirectLightRadiance( geometryViewDir, radianceNormal, material.roughness ), saturate( material.retroreflectivity ) );
	#endif
	vec3 clearcoatRadiance = vec3( 0.0 );
	#ifdef USE_CLEARCOAT
		clearcoatRadiance += getIndirectLightRadiance( reflect( - geometryViewDir, geometryClearcoatNormal ), geometryClearcoatNormal, material.clearcoatRoughness );
	#endif
#endif`,D0=`#if defined( RE_IndirectDiffuse )
	#ifdef USE_LIGHTMAP
		vec4 lightMapTexel = texture2D( lightMap, vLightMapUv );
		vec3 lightMapIrradiance = lightMapTexel.rgb * lightMapIntensity;
		irradiance += lightMapIrradiance;
	#endif
	#if defined( USE_ENVMAP ) && defined( ENVMAP_TYPE_PMREM )
		#if defined( STANDARD ) || defined( LAMBERT ) || defined( PHONG )
			irradiance += getIBLIrradiance( geometryNormal );
		#endif
	#endif
#endif
#if defined( USE_ENVMAP ) && defined( RE_IndirectSpecular )
	#ifdef USE_ANISOTROPY
		vec3 iblRadiance = getIBLAnisotropyRadiance( geometryViewDir, geometryNormal, material.roughness, material.anisotropyB, material.anisotropy );
	#else
		vec3 iblRadiance = getIBLRadiance( geometryViewDir, geometryNormal, material.roughness );
	#endif
	#ifdef USE_RETROREFLECTION
		#ifdef USE_ANISOTROPY
			vec3 retroIBLRadiance = getIBLAnisotropyRetroRadiance( geometryViewDir, geometryNormal, material.roughness, material.anisotropyB, material.anisotropy );
		#else
			vec3 retroIBLRadiance = getIBLRetroRadiance( geometryViewDir, geometryNormal, material.roughness );
		#endif
		iblRadiance = mix( iblRadiance, retroIBLRadiance, saturate( material.retroreflectivity ) );
	#endif
	radiance += iblRadiance;
	#ifdef USE_CLEARCOAT
		clearcoatRadiance += getIBLRadiance( geometryViewDir, geometryClearcoatNormal, material.clearcoatRoughness );
	#endif
#endif`,U0=`#if defined( RE_IndirectDiffuse )
	RE_IndirectDiffuse( irradiance, geometryPosition, geometryNormal, geometryViewDir, geometryClearcoatNormal, material, reflectedLight );
#endif
#if defined( RE_IndirectSpecular )
	RE_IndirectSpecular( radiance, clearcoatRadiance, geometryPosition, geometryNormal, geometryViewDir, geometryClearcoatNormal, material, reflectedLight );
#endif`,O0=`#if NUM_LIGHT_PROBE_GRIDS > 0
uniform highp sampler3D probesSH[ NUM_LIGHT_PROBE_GRIDS ];
uniform vec3 probesMin[ NUM_LIGHT_PROBE_GRIDS ];
uniform vec3 probesMax[ NUM_LIGHT_PROBE_GRIDS ];
uniform vec3 probesResolution[ NUM_LIGHT_PROBE_GRIDS ];
uniform float probesIntensity[ NUM_LIGHT_PROBE_GRIDS ];
bool isInsideLightProbeGrid( vec3 worldPos, vec3 worldNormal, vec3 probesMin, vec3 probesMax, vec3 probesResolution ) {
	vec3 spacing = ( probesMax - probesMin ) / probesResolution;
	vec3 samplePos = worldPos + worldNormal * spacing * 0.5 * step( 1.5, probesResolution );
	vec3 margin = spacing * 0.01;
	return all( greaterThanEqual( samplePos, probesMin - margin ) ) && all( lessThanEqual( samplePos, probesMax + margin ) );
}
vec3 getLightProbeGridIrradiance( highp sampler3D probesSH, vec3 probesMin, vec3 probesMax, vec3 probesResolution, vec3 worldPos, vec3 worldNormal ) {
	vec3 res = probesResolution;
	vec3 gridRange = probesMax - probesMin;
	vec3 probeSpacing = gridRange / res;
	vec3 samplePos = worldPos + worldNormal * probeSpacing * 0.5;
	vec3 uvw = clamp( ( samplePos - probesMin ) / gridRange, 0.5 / res, 1.0 - 0.5 / res );
	float nz          = res.z;
	float paddedSlices = nz + 2.0;
	float atlasDepth  = 7.0 * paddedSlices;
	float uvZBase     = uvw.z * nz + 1.0;
	vec4 s0 = textureLod( probesSH, vec3( uvw.xy, ( uvZBase                       ) / atlasDepth ), 0.0 );
	vec4 s1 = textureLod( probesSH, vec3( uvw.xy, ( uvZBase +       paddedSlices   ) / atlasDepth ), 0.0 );
	vec4 s2 = textureLod( probesSH, vec3( uvw.xy, ( uvZBase + 2.0 * paddedSlices   ) / atlasDepth ), 0.0 );
	vec4 s3 = textureLod( probesSH, vec3( uvw.xy, ( uvZBase + 3.0 * paddedSlices   ) / atlasDepth ), 0.0 );
	vec4 s4 = textureLod( probesSH, vec3( uvw.xy, ( uvZBase + 4.0 * paddedSlices   ) / atlasDepth ), 0.0 );
	vec4 s5 = textureLod( probesSH, vec3( uvw.xy, ( uvZBase + 5.0 * paddedSlices   ) / atlasDepth ), 0.0 );
	vec4 s6 = textureLod( probesSH, vec3( uvw.xy, ( uvZBase + 6.0 * paddedSlices   ) / atlasDepth ), 0.0 );
	vec3 c0 = s0.xyz;
	vec3 c1 = vec3( s0.w, s1.xy );
	vec3 c2 = vec3( s1.zw, s2.x );
	vec3 c3 = s2.yzw;
	vec3 c4 = s3.xyz;
	vec3 c5 = vec3( s3.w, s4.xy );
	vec3 c6 = vec3( s4.zw, s5.x );
	vec3 c7 = s5.yzw;
	vec3 c8 = s6.xyz;
	float x = worldNormal.x, y = worldNormal.y, z = worldNormal.z;
	vec3 result = c0 * 0.886227;
	result += c1 * 2.0 * 0.511664 * y;
	result += c2 * 2.0 * 0.511664 * z;
	result += c3 * 2.0 * 0.511664 * x;
	result += c4 * 2.0 * 0.429043 * x * y;
	result += c5 * 2.0 * 0.429043 * y * z;
	result += c6 * ( 0.743125 * z * z - 0.247708 );
	result += c7 * 2.0 * 0.429043 * x * z;
	result += c8 * 0.429043 * ( x * x - y * y );
	return max( result, vec3( 0.0 ) );
}
#endif`,F0=`#if defined( USE_LOGARITHMIC_DEPTH_BUFFER )
	gl_FragDepth = vIsPerspective == 0.0 ? gl_FragCoord.z : log2( vFragDepth ) * logDepthBufFC * 0.5;
#endif`,B0=`#if defined( USE_LOGARITHMIC_DEPTH_BUFFER )
	uniform float logDepthBufFC;
	varying float vFragDepth;
	varying float vIsPerspective;
#endif`,z0=`#ifdef USE_LOGARITHMIC_DEPTH_BUFFER
	varying float vFragDepth;
	varying float vIsPerspective;
#endif`,H0=`#ifdef USE_LOGARITHMIC_DEPTH_BUFFER
	vFragDepth = 1.0 + gl_Position.w;
	vIsPerspective = float( isPerspectiveMatrix( projectionMatrix ) );
#endif`,G0=`#ifdef USE_MAP
	vec4 sampledDiffuseColor = texture2D( map, vMapUv );
	#ifdef DECODE_VIDEO_TEXTURE
		sampledDiffuseColor = sRGBTransferEOTF( sampledDiffuseColor );
	#endif
	diffuseColor *= sampledDiffuseColor;
#endif`,V0=`#ifdef USE_MAP
	uniform sampler2D map;
#endif`,W0=`#if defined( USE_MAP ) || defined( USE_ALPHAMAP )
	#if defined( USE_POINTS_UV )
		vec2 uv = vUv;
	#else
		vec2 uv = ( uvTransform * vec3( gl_PointCoord.x, 1.0 - gl_PointCoord.y, 1 ) ).xy;
	#endif
#endif
#ifdef USE_MAP
	diffuseColor *= texture2D( map, uv );
#endif
#ifdef USE_ALPHAMAP
	diffuseColor.a *= texture2D( alphaMap, uv ).g;
#endif`,X0=`#if defined( USE_POINTS_UV )
	varying vec2 vUv;
#else
	#if defined( USE_MAP ) || defined( USE_ALPHAMAP )
		uniform mat3 uvTransform;
	#endif
#endif
#ifdef USE_MAP
	uniform sampler2D map;
#endif
#ifdef USE_ALPHAMAP
	uniform sampler2D alphaMap;
#endif`,K0=`float metalnessFactor = metalness;
#ifdef USE_METALNESSMAP
	vec4 texelMetalness = texture2D( metalnessMap, vMetalnessMapUv );
	metalnessFactor *= texelMetalness.b;
#endif`,q0=`#ifdef USE_METALNESSMAP
	uniform sampler2D metalnessMap;
#endif`,Y0=`#ifdef USE_INSTANCING_MORPH
	float morphTargetInfluences[ MORPHTARGETS_COUNT ];
	float morphTargetBaseInfluence = texelFetch( morphTexture, ivec2( 0, gl_InstanceID ), 0 ).r;
	for ( int i = 0; i < MORPHTARGETS_COUNT; i ++ ) {
		morphTargetInfluences[i] =  texelFetch( morphTexture, ivec2( i + 1, gl_InstanceID ), 0 ).r;
	}
#endif`,$0=`#if defined( USE_MORPHCOLORS )
	#if defined( USE_COLOR_ALPHA )
		vColor *= morphTargetBaseInfluence;
	#elif defined( USE_COLOR )
		vColor.rgb *= morphTargetBaseInfluence;
	#endif
	for ( int i = 0; i < MORPHTARGETS_COUNT; i ++ ) {
		#if defined( USE_COLOR_ALPHA )
			if ( morphTargetInfluences[ i ] != 0.0 ) vColor += getMorph( gl_VertexID, i, 2 ) * morphTargetInfluences[ i ];
		#elif defined( USE_COLOR )
			if ( morphTargetInfluences[ i ] != 0.0 ) vColor.rgb += getMorph( gl_VertexID, i, 2 ).rgb * morphTargetInfluences[ i ];
		#endif
	}
#endif`,Z0=`#ifdef USE_MORPHNORMALS
	objectNormal *= morphTargetBaseInfluence;
	for ( int i = 0; i < MORPHTARGETS_COUNT; i ++ ) {
		if ( morphTargetInfluences[ i ] != 0.0 ) objectNormal += getMorph( gl_VertexID, i, 1 ).xyz * morphTargetInfluences[ i ];
	}
#endif`,J0=`#ifdef USE_MORPHTARGETS
	#ifndef USE_INSTANCING_MORPH
		uniform float morphTargetBaseInfluence;
		uniform float morphTargetInfluences[ MORPHTARGETS_COUNT ];
	#endif
	uniform sampler2DArray morphTargetsTexture;
	uniform ivec2 morphTargetsTextureSize;
	vec4 getMorph( const in int vertexIndex, const in int morphTargetIndex, const in int offset ) {
		int texelIndex = vertexIndex * MORPHTARGETS_TEXTURE_STRIDE + offset;
		int y = texelIndex / morphTargetsTextureSize.x;
		int x = texelIndex - y * morphTargetsTextureSize.x;
		ivec3 morphUV = ivec3( x, y, morphTargetIndex );
		return texelFetch( morphTargetsTexture, morphUV, 0 );
	}
#endif`,j0=`#ifdef USE_MORPHTARGETS
	transformed *= morphTargetBaseInfluence;
	for ( int i = 0; i < MORPHTARGETS_COUNT; i ++ ) {
		if ( morphTargetInfluences[ i ] != 0.0 ) transformed += getMorph( gl_VertexID, i, 0 ).xyz * morphTargetInfluences[ i ];
	}
#endif`,Q0=`float faceDirection = gl_FrontFacing ? 1.0 : - 1.0;
#ifdef FLAT_SHADED
	vec3 fdx = dFdx( vViewPosition );
	vec3 fdy = dFdy( vViewPosition );
	vec3 normal = normalize( cross( fdx, fdy ) );
#else
	vec3 normal = normalize( vNormal );
	#ifdef DOUBLE_SIDED
		normal *= faceDirection;
	#endif
#endif
#if defined( USE_NORMALMAP_TANGENTSPACE ) || defined( USE_CLEARCOAT_NORMALMAP ) || defined( USE_ANISOTROPY )
	#ifdef USE_TANGENT
		mat3 tbn = mat3( normalize( vTangent ), normalize( vBitangent ), normal );
	#else
		mat3 tbn = getTangentFrame( - vViewPosition, normal,
		#if defined( USE_NORMALMAP )
			vNormalMapUv
		#elif defined( USE_CLEARCOAT_NORMALMAP )
			vClearcoatNormalMapUv
		#else
			vUv
		#endif
		);
	#endif
	#ifdef DOUBLE_SIDED
		tbn[0] *= faceDirection;
		tbn[1] *= faceDirection;
	#endif
#endif
#ifdef USE_CLEARCOAT_NORMALMAP
	#ifdef USE_TANGENT
		mat3 tbn2 = mat3( normalize( vTangent ), normalize( vBitangent ), normal );
	#else
		mat3 tbn2 = getTangentFrame( - vViewPosition, normal, vClearcoatNormalMapUv );
	#endif
	#ifdef DOUBLE_SIDED
		tbn2[0] *= faceDirection;
		tbn2[1] *= faceDirection;
	#endif
#endif
vec3 nonPerturbedNormal = normal;`,eg=`#ifdef USE_NORMALMAP_OBJECTSPACE
	normal = texture2D( normalMap, vNormalMapUv ).xyz * 2.0 - 1.0;
	#ifdef FLIP_SIDED
		normal = - normal;
	#endif
	#ifdef DOUBLE_SIDED
		normal = normal * faceDirection;
	#endif
	normal = normalize( normalMatrix * normal );
#elif defined( USE_NORMALMAP_TANGENTSPACE )
	vec3 mapN = texture2D( normalMap, vNormalMapUv ).xyz * 2.0 - 1.0;
	#if defined( USE_PACKED_NORMALMAP )
		mapN = vec3( mapN.xy, sqrt( saturate( 1.0 - dot( mapN.xy, mapN.xy ) ) ) );
	#endif
	mapN.xy *= normalScale;
	normal = normalize( tbn * mapN );
#elif defined( USE_BUMPMAP )
	normal = perturbNormalArb( - vViewPosition, normal, dHdxy_fwd(), faceDirection );
#endif`,tg=`#ifndef FLAT_SHADED
	varying vec3 vNormal;
	#ifdef USE_TANGENT
		varying vec3 vTangent;
		varying vec3 vBitangent;
	#endif
#endif`,ng=`#ifndef FLAT_SHADED
	varying vec3 vNormal;
	#ifdef USE_TANGENT
		varying vec3 vTangent;
		varying vec3 vBitangent;
	#endif
#endif`,ig=`#ifndef FLAT_SHADED
	vNormal = normalize( transformedNormal );
	#ifdef USE_TANGENT
		vTangent = normalize( transformedTangent );
		vBitangent = normalize( cross( vNormal, vTangent ) * tangent.w );
		#ifdef FLIP_SIDED
			vBitangent = - vBitangent;
		#endif
	#endif
#endif`,sg=`#ifdef USE_NORMALMAP
	uniform sampler2D normalMap;
	uniform vec2 normalScale;
#endif
#ifdef USE_NORMALMAP_OBJECTSPACE
	uniform mat3 normalMatrix;
#endif
#if ! defined ( USE_TANGENT ) && ( defined ( USE_NORMALMAP_TANGENTSPACE ) || defined ( USE_CLEARCOAT_NORMALMAP ) || defined( USE_ANISOTROPY ) )
	mat3 getTangentFrame( vec3 eye_pos, vec3 surf_norm, vec2 uv ) {
		vec3 q0 = dFdx( eye_pos.xyz );
		vec3 q1 = dFdy( eye_pos.xyz );
		vec2 st0 = dFdx( uv.st );
		vec2 st1 = dFdy( uv.st );
		vec3 N = surf_norm;
		vec3 q1perp = cross( q1, N );
		vec3 q0perp = cross( N, q0 );
		vec3 T = q1perp * st0.x + q0perp * st1.x;
		vec3 B = q1perp * st0.y + q0perp * st1.y;
		float det = max( dot( T, T ), dot( B, B ) );
		float scale = ( det == 0.0 ) ? 0.0 : inversesqrt( det );
		return mat3( T * scale, B * scale, N );
	}
#endif`,rg=`#ifdef USE_CLEARCOAT
	vec3 clearcoatNormal = nonPerturbedNormal;
#endif`,ag=`#ifdef USE_CLEARCOAT_NORMALMAP
	vec3 clearcoatMapN = texture2D( clearcoatNormalMap, vClearcoatNormalMapUv ).xyz * 2.0 - 1.0;
	clearcoatMapN.xy *= clearcoatNormalScale;
	clearcoatNormal = normalize( tbn2 * clearcoatMapN );
#endif`,og=`#ifdef USE_CLEARCOATMAP
	uniform sampler2D clearcoatMap;
#endif
#ifdef USE_CLEARCOAT_NORMALMAP
	uniform sampler2D clearcoatNormalMap;
	uniform vec2 clearcoatNormalScale;
#endif
#ifdef USE_CLEARCOAT_ROUGHNESSMAP
	uniform sampler2D clearcoatRoughnessMap;
#endif`,lg=`#ifdef USE_IRIDESCENCEMAP
	uniform sampler2D iridescenceMap;
#endif
#ifdef USE_IRIDESCENCE_THICKNESSMAP
	uniform sampler2D iridescenceThicknessMap;
#endif`,cg=`#ifdef OPAQUE
diffuseColor.a = 1.0;
#endif
#ifdef USE_TRANSMISSION
diffuseColor.a *= material.transmissionAlpha;
#endif
gl_FragColor = vec4( outgoingLight, diffuseColor.a );`,ug=`vec3 packNormalToRGB( const in vec3 normal ) {
	return normalize( normal ) * 0.5 + 0.5;
}
vec3 unpackRGBToNormal( const in vec3 rgb ) {
	return 2.0 * rgb.xyz - 1.0;
}
const float PackUpscale = 256. / 255.;const float UnpackDownscale = 255. / 256.;const float ShiftRight8 = 1. / 256.;
const float Inv255 = 1. / 255.;
const vec4 PackFactors = vec4( 1.0, 256.0, 256.0 * 256.0, 256.0 * 256.0 * 256.0 );
const vec2 UnpackFactors2 = vec2( UnpackDownscale, 1.0 / PackFactors.g );
const vec3 UnpackFactors3 = vec3( UnpackDownscale / PackFactors.rg, 1.0 / PackFactors.b );
const vec4 UnpackFactors4 = vec4( UnpackDownscale / PackFactors.rgb, 1.0 / PackFactors.a );
vec4 packDepthToRGBA( const in float v ) {
	if( v <= 0.0 )
		return vec4( 0., 0., 0., 0. );
	if( v >= 1.0 )
		return vec4( 1., 1., 1., 1. );
	float vuf;
	float af = modf( v * PackFactors.a, vuf );
	float bf = modf( vuf * ShiftRight8, vuf );
	float gf = modf( vuf * ShiftRight8, vuf );
	return vec4( vuf * Inv255, gf * PackUpscale, bf * PackUpscale, af );
}
vec3 packDepthToRGB( const in float v ) {
	if( v <= 0.0 )
		return vec3( 0., 0., 0. );
	if( v >= 1.0 )
		return vec3( 1., 1., 1. );
	float vuf;
	float bf = modf( v * PackFactors.b, vuf );
	float gf = modf( vuf * ShiftRight8, vuf );
	return vec3( vuf * Inv255, gf * PackUpscale, bf );
}
vec2 packDepthToRG( const in float v ) {
	if( v <= 0.0 )
		return vec2( 0., 0. );
	if( v >= 1.0 )
		return vec2( 1., 1. );
	float vuf;
	float gf = modf( v * 256., vuf );
	return vec2( vuf * Inv255, gf );
}
float unpackRGBAToDepth( const in vec4 v ) {
	return dot( v, UnpackFactors4 );
}
float unpackRGBToDepth( const in vec3 v ) {
	return dot( v, UnpackFactors3 );
}
float unpackRGToDepth( const in vec2 v ) {
	return v.r * UnpackFactors2.r + v.g * UnpackFactors2.g;
}
vec4 pack2HalfToRGBA( const in vec2 v ) {
	vec4 r = vec4( v.x, fract( v.x * 255.0 ), v.y, fract( v.y * 255.0 ) );
	return vec4( r.x - r.y / 255.0, r.y, r.z - r.w / 255.0, r.w );
}
vec2 unpackRGBATo2Half( const in vec4 v ) {
	return vec2( v.x + ( v.y / 255.0 ), v.z + ( v.w / 255.0 ) );
}
float viewZToOrthographicDepth( const in float viewZ, const in float near, const in float far ) {
	return ( viewZ + near ) / ( near - far );
}
float orthographicDepthToViewZ( const in float depth, const in float near, const in float far ) {
	#ifdef USE_REVERSED_DEPTH_BUFFER
	
		return depth * ( far - near ) - far;
	#else
		return depth * ( near - far ) - near;
	#endif
}
float viewZToPerspectiveDepth( const in float viewZ, const in float near, const in float far ) {
	return ( ( near + viewZ ) * far ) / ( ( far - near ) * viewZ );
}
float perspectiveDepthToViewZ( const in float depth, const in float near, const in float far ) {
	
	#ifdef USE_REVERSED_DEPTH_BUFFER
		return ( near * far ) / ( ( near - far ) * depth - near );
	#else
		return ( near * far ) / ( ( far - near ) * depth - far );
	#endif
}`,hg=`#ifdef PREMULTIPLIED_ALPHA
	gl_FragColor.rgb *= gl_FragColor.a;
#endif`,dg=`vec4 mvPosition = vec4( transformed, 1.0 );
#ifdef USE_BATCHING
	mvPosition = batchingMatrix * mvPosition;
#endif
#ifdef USE_INSTANCING
	mvPosition = instanceMatrix * mvPosition;
#endif
mvPosition = modelViewMatrix * mvPosition;
gl_Position = projectionMatrix * mvPosition;`,fg=`#ifdef DITHERING
	gl_FragColor.rgb = dithering( gl_FragColor.rgb );
#endif`,pg=`#ifdef DITHERING
	vec3 dithering( vec3 color ) {
		float grid_position = rand( gl_FragCoord.xy );
		vec3 dither_shift_RGB = vec3( 0.25 / 255.0, -0.25 / 255.0, 0.25 / 255.0 );
		dither_shift_RGB = mix( 2.0 * dither_shift_RGB, -2.0 * dither_shift_RGB, grid_position );
		return color + dither_shift_RGB;
	}
#endif`,mg=`float roughnessFactor = roughness;
#ifdef USE_ROUGHNESSMAP
	vec4 texelRoughness = texture2D( roughnessMap, vRoughnessMapUv );
	roughnessFactor *= texelRoughness.g;
#endif`,gg=`#ifdef USE_ROUGHNESSMAP
	uniform sampler2D roughnessMap;
#endif`,yg=`#if NUM_SPOT_LIGHT_COORDS > 0
	varying vec4 vSpotLightCoord[ NUM_SPOT_LIGHT_COORDS ];
#endif
#if NUM_SPOT_LIGHT_MAPS > 0
	uniform sampler2D spotLightMap[ NUM_SPOT_LIGHT_MAPS ];
#endif
#ifdef USE_SHADOWMAP
	#if NUM_SUN_LIGHT_SHADOWS > 0
		#define SUN_LIGHT_CASCADES 2
		#if defined( SHADOWMAP_TYPE_PCF )
			uniform sampler2DShadow sunShadowMap[ NUM_SUN_LIGHT_SHADOWS ];
		#else
			uniform sampler2D sunShadowMap[ NUM_SUN_LIGHT_SHADOWS ];
		#endif
		uniform mat4 sunShadowMatrix[ NUM_SUN_LIGHT_SHADOWS * SUN_LIGHT_CASCADES ];
		uniform vec4 sunShadowCascade[ NUM_SUN_LIGHT_SHADOWS * SUN_LIGHT_CASCADES ];
		varying vec4 vSunShadowWorldPosition;
		varying vec3 vSunShadowWorldNormal;
		struct SunLightShadow {
			float shadowIntensity;
			float shadowBias;
			float shadowNormalBias;
			float shadowRadius;
			vec2 shadowMapSize;
		};
		uniform SunLightShadow sunLightShadows[ NUM_SUN_LIGHT_SHADOWS ];
	#endif
	#if NUM_DIR_LIGHT_SHADOWS > 0
		#if defined( SHADOWMAP_TYPE_PCF )
			uniform sampler2DShadow directionalShadowMap[ NUM_DIR_LIGHT_SHADOWS ];
		#else
			uniform sampler2D directionalShadowMap[ NUM_DIR_LIGHT_SHADOWS ];
		#endif
		varying vec4 vDirectionalShadowCoord[ NUM_DIR_LIGHT_SHADOWS ];
		struct DirectionalLightShadow {
			float shadowIntensity;
			float shadowBias;
			float shadowNormalBias;
			float shadowRadius;
			vec2 shadowMapSize;
		};
		uniform DirectionalLightShadow directionalLightShadows[ NUM_DIR_LIGHT_SHADOWS ];
	#endif
	#if NUM_SPOT_LIGHT_SHADOWS > 0
		#if defined( SHADOWMAP_TYPE_PCF )
			uniform sampler2DShadow spotShadowMap[ NUM_SPOT_LIGHT_SHADOWS ];
		#else
			uniform sampler2D spotShadowMap[ NUM_SPOT_LIGHT_SHADOWS ];
		#endif
		struct SpotLightShadow {
			float shadowIntensity;
			float shadowBias;
			float shadowNormalBias;
			float shadowRadius;
			vec2 shadowMapSize;
		};
		uniform SpotLightShadow spotLightShadows[ NUM_SPOT_LIGHT_SHADOWS ];
	#endif
	#if NUM_POINT_LIGHT_SHADOWS > 0
		#if defined( SHADOWMAP_TYPE_PCF )
			uniform samplerCubeShadow pointShadowMap[ NUM_POINT_LIGHT_SHADOWS ];
		#elif defined( SHADOWMAP_TYPE_BASIC )
			uniform samplerCube pointShadowMap[ NUM_POINT_LIGHT_SHADOWS ];
		#endif
		varying vec4 vPointShadowCoord[ NUM_POINT_LIGHT_SHADOWS ];
		struct PointLightShadow {
			float shadowIntensity;
			float shadowBias;
			float shadowNormalBias;
			float shadowRadius;
			vec2 shadowMapSize;
			float shadowCameraNear;
			float shadowCameraFar;
		};
		uniform PointLightShadow pointLightShadows[ NUM_POINT_LIGHT_SHADOWS ];
	#endif
	#if defined( SHADOWMAP_TYPE_PCF )
		float interleavedGradientNoise( vec2 position ) {
			return fract( 52.9829189 * fract( dot( position, vec2( 0.06711056, 0.00583715 ) ) ) );
		}
		vec2 vogelDiskSample( int sampleIndex, int samplesCount, float phi ) {
			const float goldenAngle = 2.399963229728653;
			float r = sqrt( ( float( sampleIndex ) + 0.5 ) / float( samplesCount ) );
			float theta = float( sampleIndex ) * goldenAngle + phi;
			return vec2( cos( theta ), sin( theta ) ) * r;
		}
	#endif
	#if defined( SHADOWMAP_TYPE_PCF )
		float getShadow( sampler2DShadow shadowMap, vec2 shadowMapSize, float shadowIntensity, float shadowBias, float shadowRadius, vec4 shadowCoord ) {
			float shadow = 1.0;
			shadowCoord.xyz /= shadowCoord.w;
			#ifdef USE_REVERSED_DEPTH_BUFFER
				shadowCoord.z -= shadowBias;
			#else
				shadowCoord.z += shadowBias;
			#endif
			bool inFrustum = shadowCoord.x >= 0.0 && shadowCoord.x <= 1.0 && shadowCoord.y >= 0.0 && shadowCoord.y <= 1.0;
			bool frustumTest = inFrustum && shadowCoord.z <= 1.0;
			if ( frustumTest ) {
				vec2 texelSize = vec2( 1.0 ) / shadowMapSize;
				vec2 radius = shadowRadius * texelSize;
				float phi = interleavedGradientNoise( gl_FragCoord.xy ) * PI2;
				shadow = (
					texture( shadowMap, vec3( shadowCoord.xy + vogelDiskSample( 0, 5, phi ) * radius, shadowCoord.z ) ) +
					texture( shadowMap, vec3( shadowCoord.xy + vogelDiskSample( 1, 5, phi ) * radius, shadowCoord.z ) ) +
					texture( shadowMap, vec3( shadowCoord.xy + vogelDiskSample( 2, 5, phi ) * radius, shadowCoord.z ) ) +
					texture( shadowMap, vec3( shadowCoord.xy + vogelDiskSample( 3, 5, phi ) * radius, shadowCoord.z ) ) +
					texture( shadowMap, vec3( shadowCoord.xy + vogelDiskSample( 4, 5, phi ) * radius, shadowCoord.z ) )
				) * 0.2;
			}
			return mix( 1.0, shadow, shadowIntensity );
		}
	#elif defined( SHADOWMAP_TYPE_VSM )
		float getShadow( sampler2D shadowMap, vec2 shadowMapSize, float shadowIntensity, float shadowBias, float shadowRadius, vec4 shadowCoord ) {
			float shadow = 1.0;
			shadowCoord.xyz /= shadowCoord.w;
			#ifdef USE_REVERSED_DEPTH_BUFFER
				shadowCoord.z -= shadowBias;
			#else
				shadowCoord.z += shadowBias;
			#endif
			bool inFrustum = shadowCoord.x >= 0.0 && shadowCoord.x <= 1.0 && shadowCoord.y >= 0.0 && shadowCoord.y <= 1.0;
			bool frustumTest = inFrustum && shadowCoord.z <= 1.0;
			if ( frustumTest ) {
				vec2 distribution = textureLod( shadowMap, shadowCoord.xy, 0.0 ).rg;
				float mean = distribution.x;
				float variance = distribution.y * distribution.y;
				#ifdef USE_REVERSED_DEPTH_BUFFER
					float hard_shadow = step( mean, shadowCoord.z );
				#else
					float hard_shadow = step( shadowCoord.z, mean );
				#endif
				
				if ( hard_shadow == 1.0 ) {
					shadow = 1.0;
				} else {
					variance = max( variance, 0.0000001 );
					float d = shadowCoord.z - mean;
					float p_max = variance / ( variance + d * d );
					p_max = clamp( ( p_max - 0.3 ) / 0.65, 0.0, 1.0 );
					shadow = max( hard_shadow, p_max );
				}
			}
			return mix( 1.0, shadow, shadowIntensity );
		}
	#else
		float getShadow( sampler2D shadowMap, vec2 shadowMapSize, float shadowIntensity, float shadowBias, float shadowRadius, vec4 shadowCoord ) {
			float shadow = 1.0;
			shadowCoord.xyz /= shadowCoord.w;
			#ifdef USE_REVERSED_DEPTH_BUFFER
				shadowCoord.z -= shadowBias;
			#else
				shadowCoord.z += shadowBias;
			#endif
			bool inFrustum = shadowCoord.x >= 0.0 && shadowCoord.x <= 1.0 && shadowCoord.y >= 0.0 && shadowCoord.y <= 1.0;
			bool frustumTest = inFrustum && shadowCoord.z <= 1.0;
			if ( frustumTest ) {
				float depth = textureLod( shadowMap, shadowCoord.xy, 0.0 ).r;
				#ifdef USE_REVERSED_DEPTH_BUFFER
					shadow = step( depth, shadowCoord.z );
				#else
					shadow = step( shadowCoord.z, depth );
				#endif
			}
			return mix( 1.0, shadow, shadowIntensity );
		}
	#endif
	#if NUM_SUN_LIGHT_SHADOWS > 0
		float getSunShadow(
			#if defined( SHADOWMAP_TYPE_PCF )
				sampler2DShadow shadowMap,
			#else
				sampler2D shadowMap,
			#endif
			SunLightShadow sunLightShadow,
			int shadowIndex
		) {
			vec4 shadowWorldPosition = vec4( vSunShadowWorldPosition.xyz + vSunShadowWorldNormal * sunLightShadow.shadowNormalBias, 1.0 );
			float viewDepth = vSunShadowWorldPosition.w;
			int cascadeOffset = shadowIndex * SUN_LIGHT_CASCADES;
			float shadow = 1.0;
			for ( int i = SUN_LIGHT_CASCADES - 1; i >= 0; i -- ) {
				vec4 cascade = sunShadowCascade[ cascadeOffset + i ];
				if ( viewDepth >= cascade.x && viewDepth < cascade.y ) {
					float cascadeShadow = getShadow(
						shadowMap,
						sunLightShadow.shadowMapSize,
						sunLightShadow.shadowIntensity,
						sunLightShadow.shadowBias,
						sunLightShadow.shadowRadius,
						sunShadowMatrix[ cascadeOffset + i ] * shadowWorldPosition
					);
					shadow = mix( cascadeShadow, shadow, smoothstep( cascade.z, cascade.y, viewDepth ) );
				}
			}
			return shadow;
		}
	#endif
	#if NUM_POINT_LIGHT_SHADOWS > 0
	#if defined( SHADOWMAP_TYPE_PCF )
	float getPointShadow( samplerCubeShadow shadowMap, vec2 shadowMapSize, float shadowIntensity, float shadowBias, float shadowRadius, vec4 shadowCoord, float shadowCameraNear, float shadowCameraFar ) {
		float shadow = 1.0;
		vec3 lightToPosition = shadowCoord.xyz;
		vec3 bd3D = normalize( lightToPosition );
		vec3 absVec = abs( lightToPosition );
		float viewSpaceZ = max( max( absVec.x, absVec.y ), absVec.z );
		if ( viewSpaceZ - shadowCameraFar <= 0.0 && viewSpaceZ - shadowCameraNear >= 0.0 ) {
			float lightDistance = length( lightToPosition );
			float depthRange = shadowCameraFar - shadowCameraNear;
			#ifdef USE_REVERSED_DEPTH_BUFFER
				float depthA = - shadowCameraNear / depthRange - shadowBias;
				float depthB = shadowCameraNear * shadowCameraFar / ( depthRange * lightDistance );
			#else
				float depthA = shadowCameraFar / depthRange + shadowBias;
				float depthB = - shadowCameraNear * shadowCameraFar / ( depthRange * lightDistance );
			#endif
			float texelSize = shadowRadius / shadowMapSize.x;
			vec3 absDir = abs( bd3D );
			vec3 tangent = absDir.x > absDir.z ? vec3( 0.0, 1.0, 0.0 ) : vec3( 1.0, 0.0, 0.0 );
			tangent = normalize( cross( bd3D, tangent ) );
			vec3 bitangent = cross( bd3D, tangent );
			float phi = interleavedGradientNoise( gl_FragCoord.xy ) * PI2;
			shadow = 0.0;
			for ( int i = 0; i < 5; i ++ ) {
				vec2 offset = vogelDiskSample( i, 5, phi );
				vec3 direction = bd3D + ( tangent * offset.x + bitangent * offset.y ) * texelSize;
				vec3 absDirection = abs( direction );
				float dp = depthA + depthB / max( max( absDirection.x, absDirection.y ), absDirection.z );
				shadow += texture( shadowMap, vec4( direction, dp ) );
			}
			shadow *= 0.2;
		}
		return mix( 1.0, shadow, shadowIntensity );
	}
	#elif defined( SHADOWMAP_TYPE_BASIC )
	float getPointShadow( samplerCube shadowMap, vec2 shadowMapSize, float shadowIntensity, float shadowBias, float shadowRadius, vec4 shadowCoord, float shadowCameraNear, float shadowCameraFar ) {
		float shadow = 1.0;
		vec3 lightToPosition = shadowCoord.xyz;
		vec3 absVec = abs( lightToPosition );
		float viewSpaceZ = max( max( absVec.x, absVec.y ), absVec.z );
		if ( viewSpaceZ - shadowCameraFar <= 0.0 && viewSpaceZ - shadowCameraNear >= 0.0 ) {
			float dp = ( shadowCameraFar * ( viewSpaceZ - shadowCameraNear ) ) / ( viewSpaceZ * ( shadowCameraFar - shadowCameraNear ) );
			dp += shadowBias;
			vec3 bd3D = normalize( lightToPosition );
			float depth = textureLod( shadowMap, bd3D, 0.0 ).r;
			#ifdef USE_REVERSED_DEPTH_BUFFER
				depth = 1.0 - depth;
			#endif
			shadow = step( dp, depth );
		}
		return mix( 1.0, shadow, shadowIntensity );
	}
	#endif
	#endif
#endif`,vg=`#if NUM_SPOT_LIGHT_COORDS > 0
	uniform mat4 spotLightMatrix[ NUM_SPOT_LIGHT_COORDS ];
	varying vec4 vSpotLightCoord[ NUM_SPOT_LIGHT_COORDS ];
#endif
#ifdef USE_SHADOWMAP
	#if NUM_SUN_LIGHT_SHADOWS > 0
		varying vec4 vSunShadowWorldPosition;
		varying vec3 vSunShadowWorldNormal;
	#endif
	#if NUM_DIR_LIGHT_SHADOWS > 0
		uniform mat4 directionalShadowMatrix[ NUM_DIR_LIGHT_SHADOWS ];
		varying vec4 vDirectionalShadowCoord[ NUM_DIR_LIGHT_SHADOWS ];
		struct DirectionalLightShadow {
			float shadowIntensity;
			float shadowBias;
			float shadowNormalBias;
			float shadowRadius;
			vec2 shadowMapSize;
		};
		uniform DirectionalLightShadow directionalLightShadows[ NUM_DIR_LIGHT_SHADOWS ];
	#endif
	#if NUM_SPOT_LIGHT_SHADOWS > 0
		struct SpotLightShadow {
			float shadowIntensity;
			float shadowBias;
			float shadowNormalBias;
			float shadowRadius;
			vec2 shadowMapSize;
		};
		uniform SpotLightShadow spotLightShadows[ NUM_SPOT_LIGHT_SHADOWS ];
	#endif
	#if NUM_POINT_LIGHT_SHADOWS > 0
		uniform mat4 pointShadowMatrix[ NUM_POINT_LIGHT_SHADOWS ];
		varying vec4 vPointShadowCoord[ NUM_POINT_LIGHT_SHADOWS ];
		struct PointLightShadow {
			float shadowIntensity;
			float shadowBias;
			float shadowNormalBias;
			float shadowRadius;
			vec2 shadowMapSize;
			float shadowCameraNear;
			float shadowCameraFar;
		};
		uniform PointLightShadow pointLightShadows[ NUM_POINT_LIGHT_SHADOWS ];
	#endif
#endif`,xg=`#if ( defined( USE_SHADOWMAP ) && ( NUM_DIR_LIGHT_SHADOWS > 0 || NUM_SUN_LIGHT_SHADOWS > 0 || NUM_POINT_LIGHT_SHADOWS > 0 ) ) || ( NUM_SPOT_LIGHT_COORDS > 0 )
	#ifdef HAS_NORMAL
		vec3 shadowWorldNormal = transformNormalByInverseViewMatrix( transformedNormal, viewMatrix );
	#else
		vec3 shadowWorldNormal = vec3( 0.0 );
	#endif
	vec4 shadowWorldPosition;
#endif
#if defined( USE_SHADOWMAP )
	#if NUM_SUN_LIGHT_SHADOWS > 0
		vSunShadowWorldPosition = vec4( worldPosition.xyz, - mvPosition.z );
		vSunShadowWorldNormal = shadowWorldNormal;
	#endif
	#if NUM_DIR_LIGHT_SHADOWS > 0
		#pragma unroll_loop_start
		for ( int i = 0; i < NUM_DIR_LIGHT_SHADOWS; i ++ ) {
			shadowWorldPosition = worldPosition + vec4( shadowWorldNormal * directionalLightShadows[ i ].shadowNormalBias, 0 );
			vDirectionalShadowCoord[ i ] = directionalShadowMatrix[ i ] * shadowWorldPosition;
		}
		#pragma unroll_loop_end
	#endif
	#if NUM_POINT_LIGHT_SHADOWS > 0
		#pragma unroll_loop_start
		for ( int i = 0; i < NUM_POINT_LIGHT_SHADOWS; i ++ ) {
			shadowWorldPosition = worldPosition + vec4( shadowWorldNormal * pointLightShadows[ i ].shadowNormalBias, 0 );
			vPointShadowCoord[ i ] = pointShadowMatrix[ i ] * shadowWorldPosition;
		}
		#pragma unroll_loop_end
	#endif
#endif
#if NUM_SPOT_LIGHT_COORDS > 0
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_SPOT_LIGHT_COORDS; i ++ ) {
		shadowWorldPosition = worldPosition;
		#if ( defined( USE_SHADOWMAP ) && UNROLLED_LOOP_INDEX < NUM_SPOT_LIGHT_SHADOWS )
			shadowWorldPosition.xyz += shadowWorldNormal * spotLightShadows[ i ].shadowNormalBias;
		#endif
		vSpotLightCoord[ i ] = spotLightMatrix[ i ] * shadowWorldPosition;
	}
	#pragma unroll_loop_end
#endif`,_g=`float getShadowMask() {
	float shadow = 1.0;
	#ifdef USE_SHADOWMAP
	#if NUM_SUN_LIGHT_SHADOWS > 0
	SunLightShadow sunLight;
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_SUN_LIGHT_SHADOWS; i ++ ) {
		sunLight = sunLightShadows[ i ];
		shadow *= receiveShadow ? getSunShadow( sunShadowMap[ i ], sunLight, UNROLLED_LOOP_INDEX ) : 1.0;
	}
	#pragma unroll_loop_end
	#endif
	#if NUM_DIR_LIGHT_SHADOWS > 0
	DirectionalLightShadow directionalLight;
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_DIR_LIGHT_SHADOWS; i ++ ) {
		directionalLight = directionalLightShadows[ i ];
		shadow *= receiveShadow ? getShadow( directionalShadowMap[ i ], directionalLight.shadowMapSize, directionalLight.shadowIntensity, directionalLight.shadowBias, directionalLight.shadowRadius, vDirectionalShadowCoord[ i ] ) : 1.0;
	}
	#pragma unroll_loop_end
	#endif
	#if NUM_SPOT_LIGHT_SHADOWS > 0
	SpotLightShadow spotLight;
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_SPOT_LIGHT_SHADOWS; i ++ ) {
		spotLight = spotLightShadows[ i ];
		shadow *= receiveShadow ? getShadow( spotShadowMap[ i ], spotLight.shadowMapSize, spotLight.shadowIntensity, spotLight.shadowBias, spotLight.shadowRadius, vSpotLightCoord[ i ] ) : 1.0;
	}
	#pragma unroll_loop_end
	#endif
	#if NUM_POINT_LIGHT_SHADOWS > 0 && ( defined( SHADOWMAP_TYPE_PCF ) || defined( SHADOWMAP_TYPE_BASIC ) )
	PointLightShadow pointLight;
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_POINT_LIGHT_SHADOWS; i ++ ) {
		pointLight = pointLightShadows[ i ];
		shadow *= receiveShadow ? getPointShadow( pointShadowMap[ i ], pointLight.shadowMapSize, pointLight.shadowIntensity, pointLight.shadowBias, pointLight.shadowRadius, vPointShadowCoord[ i ], pointLight.shadowCameraNear, pointLight.shadowCameraFar ) : 1.0;
	}
	#pragma unroll_loop_end
	#endif
	#endif
	return shadow;
}`,bg=`#ifdef USE_SKINNING
	mat4 boneMatX = getBoneMatrix( skinIndex.x );
	mat4 boneMatY = getBoneMatrix( skinIndex.y );
	mat4 boneMatZ = getBoneMatrix( skinIndex.z );
	mat4 boneMatW = getBoneMatrix( skinIndex.w );
#endif`,Mg=`#ifdef USE_SKINNING
	uniform mat4 bindMatrix;
	uniform mat4 bindMatrixInverse;
	uniform highp sampler2D boneTexture;
	mat4 getBoneMatrix( const in float i ) {
		int size = textureSize( boneTexture, 0 ).x;
		int j = int( i ) * 4;
		int x = j % size;
		int y = j / size;
		vec4 v1 = texelFetch( boneTexture, ivec2( x, y ), 0 );
		vec4 v2 = texelFetch( boneTexture, ivec2( x + 1, y ), 0 );
		vec4 v3 = texelFetch( boneTexture, ivec2( x + 2, y ), 0 );
		vec4 v4 = texelFetch( boneTexture, ivec2( x + 3, y ), 0 );
		return mat4( v1, v2, v3, v4 );
	}
#endif`,Sg=`#ifdef USE_SKINNING
	vec4 skinVertex = bindMatrix * vec4( transformed, 1.0 );
	vec4 skinned = vec4( 0.0 );
	skinned += boneMatX * skinVertex * skinWeight.x;
	skinned += boneMatY * skinVertex * skinWeight.y;
	skinned += boneMatZ * skinVertex * skinWeight.z;
	skinned += boneMatW * skinVertex * skinWeight.w;
	transformed = ( bindMatrixInverse * skinned ).xyz;
#endif`,Eg=`#ifdef USE_SKINNING
	mat4 skinMatrix = mat4( 0.0 );
	skinMatrix += skinWeight.x * boneMatX;
	skinMatrix += skinWeight.y * boneMatY;
	skinMatrix += skinWeight.z * boneMatZ;
	skinMatrix += skinWeight.w * boneMatW;
	skinMatrix = bindMatrixInverse * skinMatrix * bindMatrix;
	objectNormal = vec4( skinMatrix * vec4( objectNormal, 0.0 ) ).xyz;
	#ifdef USE_TANGENT
		objectTangent = vec4( skinMatrix * vec4( objectTangent, 0.0 ) ).xyz;
	#endif
#endif`,Tg=`float specularStrength;
#ifdef USE_SPECULARMAP
	vec4 texelSpecular = texture2D( specularMap, vSpecularMapUv );
	specularStrength = texelSpecular.r;
#else
	specularStrength = 1.0;
#endif`,wg=`#ifdef USE_SPECULARMAP
	uniform sampler2D specularMap;
#endif`,Ag=`#if defined( TONE_MAPPING )
	gl_FragColor.rgb = toneMapping( gl_FragColor.rgb );
#endif`,Rg=`#ifndef saturate
#define saturate( a ) clamp( a, 0.0, 1.0 )
#endif
uniform float toneMappingExposure;
vec3 LinearToneMapping( vec3 color ) {
	return saturate( toneMappingExposure * color );
}
vec3 ReinhardToneMapping( vec3 color ) {
	color *= toneMappingExposure;
	return saturate( color / ( vec3( 1.0 ) + color ) );
}
vec3 CineonToneMapping( vec3 color ) {
	color *= toneMappingExposure;
	color = max( vec3( 0.0 ), color - 0.004 );
	return pow( ( color * ( 6.2 * color + 0.5 ) ) / ( color * ( 6.2 * color + 1.7 ) + 0.06 ), vec3( 2.2 ) );
}
vec3 RRTAndODTFit( vec3 v ) {
	vec3 a = v * ( v + 0.0245786 ) - 0.000090537;
	vec3 b = v * ( 0.983729 * v + 0.4329510 ) + 0.238081;
	return a / b;
}
vec3 ACESFilmicToneMapping( vec3 color ) {
	const mat3 ACESInputMat = mat3(
		vec3( 0.59719, 0.07600, 0.02840 ),		vec3( 0.35458, 0.90834, 0.13383 ),
		vec3( 0.04823, 0.01566, 0.83777 )
	);
	const mat3 ACESOutputMat = mat3(
		vec3(  1.60475, -0.10208, -0.00327 ),		vec3( -0.53108,  1.10813, -0.07276 ),
		vec3( -0.07367, -0.00605,  1.07602 )
	);
	color *= toneMappingExposure / 0.6;
	color = ACESInputMat * color;
	color = RRTAndODTFit( color );
	color = ACESOutputMat * color;
	return saturate( color );
}
const mat3 LINEAR_REC2020_TO_LINEAR_SRGB = mat3(
	vec3( 1.6605, - 0.1246, - 0.0182 ),
	vec3( - 0.5876, 1.1329, - 0.1006 ),
	vec3( - 0.0728, - 0.0083, 1.1187 )
);
const mat3 LINEAR_SRGB_TO_LINEAR_REC2020 = mat3(
	vec3( 0.6274, 0.0691, 0.0164 ),
	vec3( 0.3293, 0.9195, 0.0880 ),
	vec3( 0.0433, 0.0113, 0.8956 )
);
vec3 agxDefaultContrastApprox( vec3 x ) {
	vec3 x2 = x * x;
	vec3 x4 = x2 * x2;
	return + 15.5 * x4 * x2
		- 40.14 * x4 * x
		+ 31.96 * x4
		- 6.868 * x2 * x
		+ 0.4298 * x2
		+ 0.1191 * x
		- 0.00232;
}
vec3 AgXToneMapping( vec3 color ) {
	const mat3 AgXInsetMatrix = mat3(
		vec3( 0.856627153315983, 0.137318972929847, 0.11189821299995 ),
		vec3( 0.0951212405381588, 0.761241990602591, 0.0767994186031903 ),
		vec3( 0.0482516061458583, 0.101439036467562, 0.811302368396859 )
	);
	const mat3 AgXOutsetMatrix = mat3(
		vec3( 1.1271005818144368, - 0.1413297634984383, - 0.14132976349843826 ),
		vec3( - 0.11060664309660323, 1.157823702216272, - 0.11060664309660294 ),
		vec3( - 0.016493938717834573, - 0.016493938717834257, 1.2519364065950405 )
	);
	const float AgxMinEv = - 12.47393;	const float AgxMaxEv = 4.026069;
	color *= toneMappingExposure;
	color = LINEAR_SRGB_TO_LINEAR_REC2020 * color;
	color = AgXInsetMatrix * color;
	color = max( color, 1e-10 );	color = log2( color );
	color = ( color - AgxMinEv ) / ( AgxMaxEv - AgxMinEv );
	color = clamp( color, 0.0, 1.0 );
	color = agxDefaultContrastApprox( color );
	color = AgXOutsetMatrix * color;
	color = pow( max( vec3( 0.0 ), color ), vec3( 2.2 ) );
	color = LINEAR_REC2020_TO_LINEAR_SRGB * color;
	color = clamp( color, 0.0, 1.0 );
	return color;
}
vec3 NeutralToneMapping( vec3 color ) {
	const float StartCompression = 0.8 - 0.04;
	const float Desaturation = 0.15;
	color *= toneMappingExposure;
	float x = min( color.r, min( color.g, color.b ) );
	float offset = x < 0.08 ? x - 6.25 * x * x : 0.04;
	color -= offset;
	float peak = max( color.r, max( color.g, color.b ) );
	if ( peak < StartCompression ) return color;
	float d = 1. - StartCompression;
	float newPeak = 1. - d * d / ( peak + d - StartCompression );
	color *= newPeak / peak;
	float g = 1. - 1. / ( Desaturation * ( peak - newPeak ) + 1. );
	return mix( color, vec3( newPeak ), g );
}
vec3 CustomToneMapping( vec3 color ) { return color; }`,Cg=`#ifdef USE_TRANSMISSION
	material.transmission = transmission;
	material.transmissionAlpha = 1.0;
	material.thickness = thickness;
	material.attenuationDistance = attenuationDistance;
	material.attenuationColor = attenuationColor;
	#ifdef USE_TRANSMISSIONMAP
		material.transmission *= texture2D( transmissionMap, vTransmissionMapUv ).r;
	#endif
	#ifdef USE_THICKNESSMAP
		material.thickness *= texture2D( thicknessMap, vThicknessMapUv ).g;
	#endif
	vec3 pos = vWorldPosition;
	vec3 v = normalize( cameraPosition - pos );
	vec3 n = transformNormalByInverseViewMatrix( normal, viewMatrix );
	vec4 transmitted = getIBLVolumeRefraction(
		n, v, material.roughness, material.diffuseContribution, material.specularColorBlended, material.specularF90,
		pos, modelMatrix, viewMatrix, projectionMatrix, material.dispersion, material.ior, material.thickness,
		material.attenuationColor, material.attenuationDistance );
	material.transmissionAlpha = mix( material.transmissionAlpha, transmitted.a, material.transmission );
	totalDiffuse = mix( totalDiffuse, transmitted.rgb, material.transmission );
#endif`,Pg=`#ifdef USE_TRANSMISSION
	uniform float transmission;
	uniform float thickness;
	uniform float attenuationDistance;
	uniform vec3 attenuationColor;
	#ifdef USE_TRANSMISSIONMAP
		uniform sampler2D transmissionMap;
	#endif
	#ifdef USE_THICKNESSMAP
		uniform sampler2D thicknessMap;
	#endif
	uniform vec2 transmissionSamplerSize;
	uniform sampler2D transmissionSamplerMap;
	uniform mat4 modelMatrix;
	uniform mat4 projectionMatrix;
	varying vec3 vWorldPosition;
	float w0( float a ) {
		return ( 1.0 / 6.0 ) * ( a * ( a * ( - a + 3.0 ) - 3.0 ) + 1.0 );
	}
	float w1( float a ) {
		return ( 1.0 / 6.0 ) * ( a *  a * ( 3.0 * a - 6.0 ) + 4.0 );
	}
	float w2( float a ){
		return ( 1.0 / 6.0 ) * ( a * ( a * ( - 3.0 * a + 3.0 ) + 3.0 ) + 1.0 );
	}
	float w3( float a ) {
		return ( 1.0 / 6.0 ) * ( a * a * a );
	}
	float g0( float a ) {
		return w0( a ) + w1( a );
	}
	float g1( float a ) {
		return w2( a ) + w3( a );
	}
	float h0( float a ) {
		return - 1.0 + w1( a ) / ( w0( a ) + w1( a ) );
	}
	float h1( float a ) {
		return 1.0 + w3( a ) / ( w2( a ) + w3( a ) );
	}
	vec4 bicubic( sampler2D tex, vec2 uv, vec4 texelSize, float lod ) {
		uv = uv * texelSize.zw + 0.5;
		vec2 iuv = floor( uv );
		vec2 fuv = fract( uv );
		float g0x = g0( fuv.x );
		float g1x = g1( fuv.x );
		float h0x = h0( fuv.x );
		float h1x = h1( fuv.x );
		float h0y = h0( fuv.y );
		float h1y = h1( fuv.y );
		vec2 p0 = ( vec2( iuv.x + h0x, iuv.y + h0y ) - 0.5 ) * texelSize.xy;
		vec2 p1 = ( vec2( iuv.x + h1x, iuv.y + h0y ) - 0.5 ) * texelSize.xy;
		vec2 p2 = ( vec2( iuv.x + h0x, iuv.y + h1y ) - 0.5 ) * texelSize.xy;
		vec2 p3 = ( vec2( iuv.x + h1x, iuv.y + h1y ) - 0.5 ) * texelSize.xy;
		return g0( fuv.y ) * ( g0x * textureLod( tex, p0, lod ) + g1x * textureLod( tex, p1, lod ) ) +
			g1( fuv.y ) * ( g0x * textureLod( tex, p2, lod ) + g1x * textureLod( tex, p3, lod ) );
	}
	vec4 textureBicubic( sampler2D sampler, vec2 uv, float lod ) {
		vec2 fLodSize = vec2( textureSize( sampler, int( lod ) ) );
		vec2 cLodSize = vec2( textureSize( sampler, int( lod + 1.0 ) ) );
		vec2 fLodSizeInv = 1.0 / fLodSize;
		vec2 cLodSizeInv = 1.0 / cLodSize;
		vec4 fSample = bicubic( sampler, uv, vec4( fLodSizeInv, fLodSize ), floor( lod ) );
		vec4 cSample = bicubic( sampler, uv, vec4( cLodSizeInv, cLodSize ), ceil( lod ) );
		return mix( fSample, cSample, fract( lod ) );
	}
	vec3 getVolumeTransmissionRay( const in vec3 n, const in vec3 v, const in float thickness, const in float ior, const in mat4 modelMatrix ) {
		vec3 refractionVector = refract( - v, normalize( n ), 1.0 / ior );
		vec3 modelScale;
		modelScale.x = length( vec3( modelMatrix[ 0 ].xyz ) );
		modelScale.y = length( vec3( modelMatrix[ 1 ].xyz ) );
		modelScale.z = length( vec3( modelMatrix[ 2 ].xyz ) );
		return normalize( refractionVector ) * thickness * modelScale;
	}
	float applyIorToRoughness( const in float roughness, const in float ior ) {
		return roughness * clamp( ior * 2.0 - 2.0, 0.0, 1.0 );
	}
	vec4 getTransmissionSample( const in vec2 fragCoord, const in float roughness, const in float ior ) {
		float lod = log2( transmissionSamplerSize.x ) * applyIorToRoughness( roughness, ior );
		return textureBicubic( transmissionSamplerMap, fragCoord.xy, lod );
	}
	vec3 volumeAttenuation( const in float transmissionDistance, const in vec3 attenuationColor, const in float attenuationDistance ) {
		if ( isinf( attenuationDistance ) ) {
			return vec3( 1.0 );
		} else {
			vec3 attenuationCoefficient = -log( attenuationColor ) / attenuationDistance;
			vec3 transmittance = exp( - attenuationCoefficient * transmissionDistance );			return transmittance;
		}
	}
	vec4 getIBLVolumeRefraction( const in vec3 n, const in vec3 v, const in float roughness, const in vec3 diffuseColor,
		const in vec3 specularColor, const in float specularF90, const in vec3 position, const in mat4 modelMatrix,
		const in mat4 viewMatrix, const in mat4 projMatrix, const in float dispersion, const in float ior, const in float thickness,
		const in vec3 attenuationColor, const in float attenuationDistance ) {
		vec4 transmittedLight;
		vec3 transmittance;
		#ifdef USE_DISPERSION
			float halfSpread = ( ior - 1.0 ) * 0.025 * dispersion;
			vec3 iors = vec3( ior - halfSpread, ior, ior + halfSpread );
			for ( int i = 0; i < 3; i ++ ) {
				vec3 transmissionRay = getVolumeTransmissionRay( n, v, thickness, iors[ i ], modelMatrix );
				vec3 refractedRayExit = position + transmissionRay;
				vec4 ndcPos = projMatrix * viewMatrix * vec4( refractedRayExit, 1.0 );
				vec2 refractionCoords = ndcPos.xy / ndcPos.w;
				refractionCoords += 1.0;
				refractionCoords /= 2.0;
				vec4 transmissionSample = getTransmissionSample( refractionCoords, roughness, iors[ i ] );
				transmittedLight[ i ] = transmissionSample[ i ];
				transmittedLight.a += transmissionSample.a;
				transmittance[ i ] = diffuseColor[ i ] * volumeAttenuation( length( transmissionRay ), attenuationColor, attenuationDistance )[ i ];
			}
			transmittedLight.a /= 3.0;
		#else
			vec3 transmissionRay = getVolumeTransmissionRay( n, v, thickness, ior, modelMatrix );
			vec3 refractedRayExit = position + transmissionRay;
			vec4 ndcPos = projMatrix * viewMatrix * vec4( refractedRayExit, 1.0 );
			vec2 refractionCoords = ndcPos.xy / ndcPos.w;
			refractionCoords += 1.0;
			refractionCoords /= 2.0;
			transmittedLight = getTransmissionSample( refractionCoords, roughness, ior );
			transmittance = diffuseColor * volumeAttenuation( length( transmissionRay ), attenuationColor, attenuationDistance );
		#endif
		vec3 attenuatedColor = transmittance * transmittedLight.rgb;
		vec3 F = EnvironmentBRDF( n, v, specularColor, specularF90, roughness );
		float transmittanceFactor = ( transmittance.r + transmittance.g + transmittance.b ) / 3.0;
		return vec4( ( 1.0 - F ) * attenuatedColor, 1.0 - ( 1.0 - transmittedLight.a ) * transmittanceFactor );
	}
#endif`,Ig=`#if defined( USE_UV ) || defined( USE_ANISOTROPY )
	varying vec2 vUv;
#endif
#ifdef USE_MAP
	varying vec2 vMapUv;
#endif
#ifdef USE_ALPHAMAP
	varying vec2 vAlphaMapUv;
#endif
#ifdef USE_LIGHTMAP
	varying vec2 vLightMapUv;
#endif
#ifdef USE_AOMAP
	varying vec2 vAoMapUv;
#endif
#ifdef USE_BUMPMAP
	varying vec2 vBumpMapUv;
#endif
#ifdef USE_NORMALMAP
	varying vec2 vNormalMapUv;
#endif
#ifdef USE_EMISSIVEMAP
	varying vec2 vEmissiveMapUv;
#endif
#ifdef USE_METALNESSMAP
	varying vec2 vMetalnessMapUv;
#endif
#ifdef USE_ROUGHNESSMAP
	varying vec2 vRoughnessMapUv;
#endif
#ifdef USE_DIFFUSE_ROUGHNESSMAP
	varying vec2 vDiffuseRoughnessMapUv;
#endif
#ifdef USE_ANISOTROPYMAP
	varying vec2 vAnisotropyMapUv;
#endif
#ifdef USE_CLEARCOATMAP
	varying vec2 vClearcoatMapUv;
#endif
#ifdef USE_CLEARCOAT_NORMALMAP
	varying vec2 vClearcoatNormalMapUv;
#endif
#ifdef USE_CLEARCOAT_ROUGHNESSMAP
	varying vec2 vClearcoatRoughnessMapUv;
#endif
#ifdef USE_IRIDESCENCEMAP
	varying vec2 vIridescenceMapUv;
#endif
#ifdef USE_IRIDESCENCE_THICKNESSMAP
	varying vec2 vIridescenceThicknessMapUv;
#endif
#ifdef USE_SHEEN_COLORMAP
	varying vec2 vSheenColorMapUv;
#endif
#ifdef USE_SHEEN_ROUGHNESSMAP
	varying vec2 vSheenRoughnessMapUv;
#endif
#ifdef USE_SPECULARMAP
	varying vec2 vSpecularMapUv;
#endif
#ifdef USE_SPECULAR_COLORMAP
	varying vec2 vSpecularColorMapUv;
#endif
#ifdef USE_SPECULAR_INTENSITYMAP
	varying vec2 vSpecularIntensityMapUv;
#endif
#ifdef USE_TRANSMISSIONMAP
	uniform mat3 transmissionMapTransform;
	varying vec2 vTransmissionMapUv;
#endif
#ifdef USE_THICKNESSMAP
	uniform mat3 thicknessMapTransform;
	varying vec2 vThicknessMapUv;
#endif`,kg=`#if defined( USE_UV ) || defined( USE_ANISOTROPY )
	varying vec2 vUv;
#endif
#ifdef USE_MAP
	uniform mat3 mapTransform;
	varying vec2 vMapUv;
#endif
#ifdef USE_ALPHAMAP
	uniform mat3 alphaMapTransform;
	varying vec2 vAlphaMapUv;
#endif
#ifdef USE_LIGHTMAP
	uniform mat3 lightMapTransform;
	varying vec2 vLightMapUv;
#endif
#ifdef USE_AOMAP
	uniform mat3 aoMapTransform;
	varying vec2 vAoMapUv;
#endif
#ifdef USE_BUMPMAP
	uniform mat3 bumpMapTransform;
	varying vec2 vBumpMapUv;
#endif
#ifdef USE_NORMALMAP
	uniform mat3 normalMapTransform;
	varying vec2 vNormalMapUv;
#endif
#ifdef USE_DISPLACEMENTMAP
	uniform mat3 displacementMapTransform;
	varying vec2 vDisplacementMapUv;
#endif
#ifdef USE_EMISSIVEMAP
	uniform mat3 emissiveMapTransform;
	varying vec2 vEmissiveMapUv;
#endif
#ifdef USE_METALNESSMAP
	uniform mat3 metalnessMapTransform;
	varying vec2 vMetalnessMapUv;
#endif
#ifdef USE_ROUGHNESSMAP
	uniform mat3 roughnessMapTransform;
	varying vec2 vRoughnessMapUv;
#endif
#ifdef USE_DIFFUSE_ROUGHNESSMAP
	uniform mat3 diffuseRoughnessMapTransform;
	varying vec2 vDiffuseRoughnessMapUv;
#endif
#ifdef USE_ANISOTROPYMAP
	uniform mat3 anisotropyMapTransform;
	varying vec2 vAnisotropyMapUv;
#endif
#ifdef USE_CLEARCOATMAP
	uniform mat3 clearcoatMapTransform;
	varying vec2 vClearcoatMapUv;
#endif
#ifdef USE_CLEARCOAT_NORMALMAP
	uniform mat3 clearcoatNormalMapTransform;
	varying vec2 vClearcoatNormalMapUv;
#endif
#ifdef USE_CLEARCOAT_ROUGHNESSMAP
	uniform mat3 clearcoatRoughnessMapTransform;
	varying vec2 vClearcoatRoughnessMapUv;
#endif
#ifdef USE_SHEEN_COLORMAP
	uniform mat3 sheenColorMapTransform;
	varying vec2 vSheenColorMapUv;
#endif
#ifdef USE_SHEEN_ROUGHNESSMAP
	uniform mat3 sheenRoughnessMapTransform;
	varying vec2 vSheenRoughnessMapUv;
#endif
#ifdef USE_IRIDESCENCEMAP
	uniform mat3 iridescenceMapTransform;
	varying vec2 vIridescenceMapUv;
#endif
#ifdef USE_IRIDESCENCE_THICKNESSMAP
	uniform mat3 iridescenceThicknessMapTransform;
	varying vec2 vIridescenceThicknessMapUv;
#endif
#ifdef USE_SPECULARMAP
	uniform mat3 specularMapTransform;
	varying vec2 vSpecularMapUv;
#endif
#ifdef USE_SPECULAR_COLORMAP
	uniform mat3 specularColorMapTransform;
	varying vec2 vSpecularColorMapUv;
#endif
#ifdef USE_SPECULAR_INTENSITYMAP
	uniform mat3 specularIntensityMapTransform;
	varying vec2 vSpecularIntensityMapUv;
#endif
#ifdef USE_TRANSMISSIONMAP
	uniform mat3 transmissionMapTransform;
	varying vec2 vTransmissionMapUv;
#endif
#ifdef USE_THICKNESSMAP
	uniform mat3 thicknessMapTransform;
	varying vec2 vThicknessMapUv;
#endif`,Lg=`#if defined( USE_UV ) || defined( USE_ANISOTROPY )
	vUv = vec3( uv, 1 ).xy;
#endif
#ifdef USE_MAP
	vMapUv = ( mapTransform * vec3( MAP_UV, 1 ) ).xy;
#endif
#ifdef USE_ALPHAMAP
	vAlphaMapUv = ( alphaMapTransform * vec3( ALPHAMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_LIGHTMAP
	vLightMapUv = ( lightMapTransform * vec3( LIGHTMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_AOMAP
	vAoMapUv = ( aoMapTransform * vec3( AOMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_BUMPMAP
	vBumpMapUv = ( bumpMapTransform * vec3( BUMPMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_NORMALMAP
	vNormalMapUv = ( normalMapTransform * vec3( NORMALMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_DISPLACEMENTMAP
	vDisplacementMapUv = ( displacementMapTransform * vec3( DISPLACEMENTMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_EMISSIVEMAP
	vEmissiveMapUv = ( emissiveMapTransform * vec3( EMISSIVEMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_METALNESSMAP
	vMetalnessMapUv = ( metalnessMapTransform * vec3( METALNESSMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_ROUGHNESSMAP
	vRoughnessMapUv = ( roughnessMapTransform * vec3( ROUGHNESSMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_DIFFUSE_ROUGHNESSMAP
	vDiffuseRoughnessMapUv = ( diffuseRoughnessMapTransform * vec3( DIFFUSE_ROUGHNESSMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_ANISOTROPYMAP
	vAnisotropyMapUv = ( anisotropyMapTransform * vec3( ANISOTROPYMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_CLEARCOATMAP
	vClearcoatMapUv = ( clearcoatMapTransform * vec3( CLEARCOATMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_CLEARCOAT_NORMALMAP
	vClearcoatNormalMapUv = ( clearcoatNormalMapTransform * vec3( CLEARCOAT_NORMALMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_CLEARCOAT_ROUGHNESSMAP
	vClearcoatRoughnessMapUv = ( clearcoatRoughnessMapTransform * vec3( CLEARCOAT_ROUGHNESSMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_IRIDESCENCEMAP
	vIridescenceMapUv = ( iridescenceMapTransform * vec3( IRIDESCENCEMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_IRIDESCENCE_THICKNESSMAP
	vIridescenceThicknessMapUv = ( iridescenceThicknessMapTransform * vec3( IRIDESCENCE_THICKNESSMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_SHEEN_COLORMAP
	vSheenColorMapUv = ( sheenColorMapTransform * vec3( SHEEN_COLORMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_SHEEN_ROUGHNESSMAP
	vSheenRoughnessMapUv = ( sheenRoughnessMapTransform * vec3( SHEEN_ROUGHNESSMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_SPECULARMAP
	vSpecularMapUv = ( specularMapTransform * vec3( SPECULARMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_SPECULAR_COLORMAP
	vSpecularColorMapUv = ( specularColorMapTransform * vec3( SPECULAR_COLORMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_SPECULAR_INTENSITYMAP
	vSpecularIntensityMapUv = ( specularIntensityMapTransform * vec3( SPECULAR_INTENSITYMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_TRANSMISSIONMAP
	vTransmissionMapUv = ( transmissionMapTransform * vec3( TRANSMISSIONMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_THICKNESSMAP
	vThicknessMapUv = ( thicknessMapTransform * vec3( THICKNESSMAP_UV, 1 ) ).xy;
#endif`,Ng=`#if defined( USE_ENVMAP ) || defined( DISTANCE ) || defined ( USE_SHADOWMAP ) || defined ( USE_TRANSMISSION ) || NUM_SPOT_LIGHT_COORDS > 0
	vec4 worldPosition = vec4( transformed, 1.0 );
	#ifdef USE_BATCHING
		worldPosition = batchingMatrix * worldPosition;
	#endif
	#ifdef USE_INSTANCING
		worldPosition = instanceMatrix * worldPosition;
	#endif
	worldPosition = modelMatrix * worldPosition;
#endif`,Dg=`varying vec2 vUv;
uniform mat3 uvTransform;
void main() {
	vUv = ( uvTransform * vec3( uv, 1 ) ).xy;
	gl_Position = vec4( position.xy, 1.0, 1.0 );
}`,Ug=`uniform sampler2D t2D;
uniform float backgroundIntensity;
varying vec2 vUv;
void main() {
	vec4 texColor = texture2D( t2D, vUv );
	#ifdef DECODE_VIDEO_TEXTURE
		texColor = vec4( mix( pow( texColor.rgb * 0.9478672986 + vec3( 0.0521327014 ), vec3( 2.4 ) ), texColor.rgb * 0.0773993808, vec3( lessThanEqual( texColor.rgb, vec3( 0.04045 ) ) ) ), texColor.w );
	#endif
	texColor.rgb *= backgroundIntensity;
	gl_FragColor = texColor;
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
}`,Og=`varying vec3 vWorldDirection;
#include <common>
void main() {
	vWorldDirection = transformDirection( position, modelMatrix );
	#include <begin_vertex>
	#include <project_vertex>
	gl_Position.z = gl_Position.w;
}`,Fg=`uniform float backgroundBlurriness;
uniform float backgroundIntensity;
uniform mat3 backgroundRotation;
varying vec3 vWorldDirection;
#include <envmap_common_pars_fragment>
#ifndef ENVMAP_TYPE_PMREM
vec3 cubeDirection( int axis, float side, vec2 uv ) {
	vec3 d = vec3( 2.0 * uv - 1.0, side );
	return axis == 0 ? d.zxy : axis == 1 ? d.yzx : d;
}
vec4 sampleBlurred( vec3 direction ) {
	vec3 a = abs( direction );
	int axis = a.x > a.z && a.x > a.y ? 0 : a.z > a.y ? 2 : 1;
	vec3 d = direction / max( max( a.x, a.y ), a.z );
	float side = d[ axis ];
	vec2 uv = 0.5 * ( axis == 0 ? d.yz : axis == 1 ? d.zx : d.xy ) + 0.5;
	float size = float( textureSize( envMap, 0 ).x );
	vec2 p = uv * size - 0.5;
	vec2 i = floor( p );
	vec2 f = p - i;
	vec2 s1 = ( 1.0 + f * ( 3.0 + f * ( 3.0 - 2.0 * f ) ) ) / 6.0;
	vec2 s0 = 1.0 - s1;
	vec2 q = 1.0 - f;
	vec2 t0 = ( i + 0.5 - q * q * q / ( 6.0 * s0 ) ) / size;
	vec2 t1 = ( i + 1.5 + f * f * f / ( 6.0 * s1 ) ) / size;
	return mix(
		mix( textureCube( envMap, cubeDirection( axis, side, t0 ) ), textureCube( envMap, cubeDirection( axis, side, vec2( t1.x, t0.y ) ) ), s1.x ),
		mix( textureCube( envMap, cubeDirection( axis, side, vec2( t0.x, t1.y ) ) ), textureCube( envMap, cubeDirection( axis, side, t1 ) ), s1.x ),
		s1.y
	);
}
#endif
void main() {
	#ifdef ENVMAP_TYPE_PMREM
		vec4 texColor = textureLod( envMap, backgroundRotation * vWorldDirection, roughnessToMip( backgroundBlurriness ) );
	#else
		vec3 direction = backgroundRotation * vWorldDirection;
		vec4 texColor;
		if ( backgroundBlurriness > 0.0 ) {
			texColor = sampleBlurred( direction );
		} else {
			texColor = textureCube( envMap, direction );
		}
	#endif
	texColor.rgb *= backgroundIntensity;
	gl_FragColor = texColor;
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
}`,Bg=`varying vec3 vWorldDirection;
#include <common>
void main() {
	vWorldDirection = transformDirection( position, modelMatrix );
	#include <begin_vertex>
	#include <project_vertex>
	gl_Position.z = gl_Position.w;
}`,zg=`uniform samplerCube tCube;
uniform float tFlip;
uniform float opacity;
varying vec3 vWorldDirection;
void main() {
	vec4 texColor = textureCube( tCube, vec3( tFlip * vWorldDirection.x, vWorldDirection.yz ) );
	gl_FragColor = texColor;
	gl_FragColor.a *= opacity;
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
}`,Hg=`#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <displacementmap_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
varying vec2 vHighPrecisionZW;
void main() {
	#include <uv_vertex>
	#include <batching_vertex>
	#include <skinbase_vertex>
	#include <morphinstance_vertex>
	#ifdef USE_DISPLACEMENTMAP
		#include <beginnormal_vertex>
		#include <morphnormal_vertex>
		#include <skinnormal_vertex>
	#endif
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <displacementmap_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	vHighPrecisionZW = gl_Position.zw;
}`,Gg=`#if DEPTH_PACKING == 3200
	uniform float opacity;
#endif
#include <common>
#include <packing>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
varying vec2 vHighPrecisionZW;
void main() {
	vec4 diffuseColor = vec4( 1.0 );
	#include <clipping_planes_fragment>
	#if DEPTH_PACKING == 3200
		diffuseColor.a = opacity;
	#endif
	#include <map_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	#include <logdepthbuf_fragment>
	#ifdef USE_REVERSED_DEPTH_BUFFER
		float fragCoordZ = vHighPrecisionZW[ 0 ] / vHighPrecisionZW[ 1 ];
	#else
		float fragCoordZ = 0.5 * vHighPrecisionZW[ 0 ] / vHighPrecisionZW[ 1 ] + 0.5;
	#endif
	#if DEPTH_PACKING == 3200
		gl_FragColor = vec4( vec3( 1.0 - fragCoordZ ), opacity );
	#elif DEPTH_PACKING == 3201
		gl_FragColor = packDepthToRGBA( fragCoordZ );
	#elif DEPTH_PACKING == 3202
		gl_FragColor = vec4( packDepthToRGB( fragCoordZ ), 1.0 );
	#elif DEPTH_PACKING == 3203
		gl_FragColor = vec4( packDepthToRG( fragCoordZ ), 0.0, 1.0 );
	#endif
}`,Vg=`#define DISTANCE
varying vec3 vWorldPosition;
#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <displacementmap_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	#include <batching_vertex>
	#include <skinbase_vertex>
	#include <morphinstance_vertex>
	#ifdef USE_DISPLACEMENTMAP
		#include <beginnormal_vertex>
		#include <morphnormal_vertex>
		#include <skinnormal_vertex>
	#endif
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <displacementmap_vertex>
	#include <project_vertex>
	#include <worldpos_vertex>
	#include <clipping_planes_vertex>
	vWorldPosition = worldPosition.xyz;
}`,Wg=`#define DISTANCE
uniform vec3 referencePosition;
uniform float nearDistance;
uniform float farDistance;
varying vec3 vWorldPosition;
#include <common>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( 1.0 );
	#include <clipping_planes_fragment>
	#include <map_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	float dist = length( vWorldPosition - referencePosition );
	dist = ( dist - nearDistance ) / ( farDistance - nearDistance );
	dist = saturate( dist );
	gl_FragColor = vec4( dist, 0.0, 0.0, 1.0 );
}`,Xg=`varying vec3 vWorldDirection;
#include <common>
void main() {
	vWorldDirection = transformDirection( position, modelMatrix );
	#include <begin_vertex>
	#include <project_vertex>
}`,Kg=`uniform sampler2D tEquirect;
varying vec3 vWorldDirection;
#include <common>
void main() {
	vec3 direction = normalize( vWorldDirection );
	vec2 sampleUV = equirectUv( direction );
	gl_FragColor = texture2D( tEquirect, sampleUV );
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
}`,qg=`uniform float scale;
attribute float lineDistance;
varying float vLineDistance;
#include <common>
#include <uv_pars_vertex>
#include <color_pars_vertex>
#include <fog_pars_vertex>
#include <morphtarget_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	vLineDistance = scale * lineDistance;
	#include <uv_vertex>
	#include <color_vertex>
	#include <morphinstance_vertex>
	#include <morphcolor_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	#include <fog_vertex>
}`,Yg=`uniform vec3 diffuse;
uniform float opacity;
uniform float dashSize;
uniform float totalSize;
varying float vLineDistance;
#include <common>
#include <color_pars_fragment>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <fog_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( diffuse, opacity );
	#include <clipping_planes_fragment>
	if ( mod( vLineDistance, totalSize ) > dashSize ) {
		discard;
	}
	vec3 outgoingLight = vec3( 0.0 );
	#include <logdepthbuf_fragment>
	#include <map_fragment>
	#include <color_fragment>
	outgoingLight = diffuseColor.rgb;
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
	#include <premultiplied_alpha_fragment>
}`,$g=`#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <envmap_pars_vertex>
#include <color_pars_vertex>
#include <fog_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	#include <color_vertex>
	#include <morphinstance_vertex>
	#include <morphcolor_vertex>
	#include <batching_vertex>
	#if defined ( USE_ENVMAP ) || defined ( USE_SKINNING )
		#include <beginnormal_vertex>
		#include <morphnormal_vertex>
		#include <skinbase_vertex>
		#include <skinnormal_vertex>
		#include <defaultnormal_vertex>
	#endif
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	#include <worldpos_vertex>
	#include <envmap_vertex>
	#include <fog_vertex>
}`,Zg=`uniform vec3 diffuse;
uniform float opacity;
#ifndef FLAT_SHADED
	varying vec3 vNormal;
#endif
#include <common>
#include <dithering_pars_fragment>
#include <color_pars_fragment>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <aomap_pars_fragment>
#include <lightmap_pars_fragment>
#include <envmap_common_pars_fragment>
#include <envmap_pars_fragment>
#include <fog_pars_fragment>
#include <specularmap_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( diffuse, opacity );
	#include <clipping_planes_fragment>
	#include <logdepthbuf_fragment>
	#include <map_fragment>
	#include <color_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	#include <specularmap_fragment>
	ReflectedLight reflectedLight = ReflectedLight( vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ) );
	#ifdef USE_LIGHTMAP
		vec4 lightMapTexel = texture2D( lightMap, vLightMapUv );
		reflectedLight.indirectDiffuse += lightMapTexel.rgb * lightMapIntensity * RECIPROCAL_PI;
	#else
		reflectedLight.indirectDiffuse += vec3( 1.0 );
	#endif
	#include <aomap_fragment>
	reflectedLight.indirectDiffuse *= diffuseColor.rgb;
	vec3 outgoingLight = reflectedLight.indirectDiffuse;
	#include <envmap_fragment>
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
	#include <premultiplied_alpha_fragment>
	#include <dithering_fragment>
}`,Jg=`#define LAMBERT
varying vec3 vViewPosition;
#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <displacementmap_pars_vertex>
#include <envmap_pars_vertex>
#include <color_pars_vertex>
#include <fog_pars_vertex>
#include <normal_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <shadowmap_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	#include <color_vertex>
	#include <morphinstance_vertex>
	#include <morphcolor_vertex>
	#include <batching_vertex>
	#include <beginnormal_vertex>
	#include <morphnormal_vertex>
	#include <skinbase_vertex>
	#include <skinnormal_vertex>
	#include <defaultnormal_vertex>
	#include <normal_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <displacementmap_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	vViewPosition = - mvPosition.xyz;
	#include <worldpos_vertex>
	#include <envmap_vertex>
	#include <shadowmap_vertex>
	#include <fog_vertex>
}`,jg=`#define LAMBERT
uniform vec3 diffuse;
uniform vec3 emissive;
uniform float opacity;
#include <common>
#include <dithering_pars_fragment>
#include <color_pars_fragment>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <aomap_pars_fragment>
#include <lightmap_pars_fragment>
#include <emissivemap_pars_fragment>
#include <envmap_common_pars_fragment>
#include <envmap_pars_fragment>
#include <envmap_physical_pars_fragment>
#include <fog_pars_fragment>
#include <bsdfs>
#include <lights_pars_begin>
#include <normal_pars_fragment>
#include <lights_lambert_pars_fragment>
#include <shadowmap_pars_fragment>
#include <bumpmap_pars_fragment>
#include <normalmap_pars_fragment>
#include <specularmap_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( diffuse, opacity );
	#include <clipping_planes_fragment>
	ReflectedLight reflectedLight = ReflectedLight( vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ) );
	vec3 totalEmissiveRadiance = emissive;
	#include <logdepthbuf_fragment>
	#include <map_fragment>
	#include <color_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	#include <specularmap_fragment>
	#include <normal_fragment_begin>
	#include <normal_fragment_maps>
	#include <emissivemap_fragment>
	#include <lights_lambert_fragment>
	#include <lights_fragment_begin>
	#include <lights_fragment_maps>
	#include <lights_fragment_end>
	#include <aomap_fragment>
	vec3 outgoingLight = reflectedLight.directDiffuse + reflectedLight.indirectDiffuse + totalEmissiveRadiance;
	#include <envmap_fragment>
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
	#include <premultiplied_alpha_fragment>
	#include <dithering_fragment>
}`,Qg=`#define MATCAP
varying vec3 vViewPosition;
#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <color_pars_vertex>
#include <displacementmap_pars_vertex>
#include <fog_pars_vertex>
#include <normal_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	#include <color_vertex>
	#include <morphinstance_vertex>
	#include <morphcolor_vertex>
	#include <batching_vertex>
	#include <beginnormal_vertex>
	#include <morphnormal_vertex>
	#include <skinbase_vertex>
	#include <skinnormal_vertex>
	#include <defaultnormal_vertex>
	#include <normal_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <displacementmap_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	#include <fog_vertex>
	vViewPosition = - mvPosition.xyz;
}`,ey=`#define MATCAP
uniform vec3 diffuse;
uniform float opacity;
uniform sampler2D matcap;
varying vec3 vViewPosition;
#include <common>
#include <dithering_pars_fragment>
#include <color_pars_fragment>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <fog_pars_fragment>
#include <normal_pars_fragment>
#include <bumpmap_pars_fragment>
#include <normalmap_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( diffuse, opacity );
	#include <clipping_planes_fragment>
	#include <logdepthbuf_fragment>
	#include <map_fragment>
	#include <color_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	#include <normal_fragment_begin>
	#include <normal_fragment_maps>
	vec3 viewDir = normalize( vViewPosition );
	vec3 x = normalize( vec3( viewDir.z, 0.0, - viewDir.x ) );
	vec3 y = cross( viewDir, x );
	vec2 uv = vec2( dot( x, normal ), dot( y, normal ) ) * 0.495 + 0.5;
	#ifdef USE_MATCAP
		vec4 matcapColor = texture2D( matcap, uv );
	#else
		vec4 matcapColor = vec4( vec3( mix( 0.2, 0.8, uv.y ) ), 1.0 );
	#endif
	vec3 outgoingLight = diffuseColor.rgb * matcapColor.rgb;
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
	#include <premultiplied_alpha_fragment>
	#include <dithering_fragment>
}`,ty=`#define NORMAL
#if defined( FLAT_SHADED ) || defined( USE_BUMPMAP ) || defined( USE_NORMALMAP_TANGENTSPACE )
	varying vec3 vViewPosition;
#endif
#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <displacementmap_pars_vertex>
#include <normal_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	#include <batching_vertex>
	#include <beginnormal_vertex>
	#include <morphinstance_vertex>
	#include <morphnormal_vertex>
	#include <skinbase_vertex>
	#include <skinnormal_vertex>
	#include <defaultnormal_vertex>
	#include <normal_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <displacementmap_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
#if defined( FLAT_SHADED ) || defined( USE_BUMPMAP ) || defined( USE_NORMALMAP_TANGENTSPACE )
	vViewPosition = - mvPosition.xyz;
#endif
}`,ny=`#define NORMAL
uniform float opacity;
#if defined( FLAT_SHADED ) || defined( USE_BUMPMAP ) || defined( USE_NORMALMAP_TANGENTSPACE )
	varying vec3 vViewPosition;
#endif
#include <uv_pars_fragment>
#include <normal_pars_fragment>
#include <bumpmap_pars_fragment>
#include <normalmap_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( 0.0, 0.0, 0.0, opacity );
	#include <clipping_planes_fragment>
	#include <logdepthbuf_fragment>
	#include <normal_fragment_begin>
	#include <normal_fragment_maps>
	gl_FragColor = vec4( normalize( normal ) * 0.5 + 0.5, diffuseColor.a );
	#ifdef OPAQUE
		gl_FragColor.a = 1.0;
	#endif
}`,iy=`#define PHONG
varying vec3 vViewPosition;
#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <displacementmap_pars_vertex>
#include <envmap_pars_vertex>
#include <color_pars_vertex>
#include <fog_pars_vertex>
#include <normal_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <shadowmap_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	#include <color_vertex>
	#include <morphcolor_vertex>
	#include <batching_vertex>
	#include <beginnormal_vertex>
	#include <morphinstance_vertex>
	#include <morphnormal_vertex>
	#include <skinbase_vertex>
	#include <skinnormal_vertex>
	#include <defaultnormal_vertex>
	#include <normal_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <displacementmap_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	vViewPosition = - mvPosition.xyz;
	#include <worldpos_vertex>
	#include <envmap_vertex>
	#include <shadowmap_vertex>
	#include <fog_vertex>
}`,sy=`#define PHONG
uniform vec3 diffuse;
uniform vec3 emissive;
uniform vec3 specular;
uniform float shininess;
uniform float opacity;
#include <common>
#include <dithering_pars_fragment>
#include <color_pars_fragment>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <aomap_pars_fragment>
#include <lightmap_pars_fragment>
#include <emissivemap_pars_fragment>
#include <envmap_common_pars_fragment>
#include <envmap_pars_fragment>
#include <envmap_physical_pars_fragment>
#include <fog_pars_fragment>
#include <bsdfs>
#include <lights_pars_begin>
#include <normal_pars_fragment>
#include <lights_phong_pars_fragment>
#include <shadowmap_pars_fragment>
#include <bumpmap_pars_fragment>
#include <normalmap_pars_fragment>
#include <specularmap_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( diffuse, opacity );
	#include <clipping_planes_fragment>
	ReflectedLight reflectedLight = ReflectedLight( vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ) );
	vec3 totalEmissiveRadiance = emissive;
	#include <logdepthbuf_fragment>
	#include <map_fragment>
	#include <color_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	#include <specularmap_fragment>
	#include <normal_fragment_begin>
	#include <normal_fragment_maps>
	#include <emissivemap_fragment>
	#include <lights_phong_fragment>
	#include <lights_fragment_begin>
	#include <lights_fragment_maps>
	#include <lights_fragment_end>
	#include <aomap_fragment>
	vec3 outgoingLight = reflectedLight.directDiffuse + reflectedLight.indirectDiffuse + reflectedLight.directSpecular + reflectedLight.indirectSpecular + totalEmissiveRadiance;
	#include <envmap_fragment>
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
	#include <premultiplied_alpha_fragment>
	#include <dithering_fragment>
}`,ry=`#define STANDARD
varying vec3 vViewPosition;
#ifdef USE_TRANSMISSION
	varying vec3 vWorldPosition;
#endif
#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <displacementmap_pars_vertex>
#include <color_pars_vertex>
#include <fog_pars_vertex>
#include <normal_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <shadowmap_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	#include <color_vertex>
	#include <morphinstance_vertex>
	#include <morphcolor_vertex>
	#include <batching_vertex>
	#include <beginnormal_vertex>
	#include <morphnormal_vertex>
	#include <skinbase_vertex>
	#include <skinnormal_vertex>
	#include <defaultnormal_vertex>
	#include <normal_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <displacementmap_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	vViewPosition = - mvPosition.xyz;
	#include <worldpos_vertex>
	#include <shadowmap_vertex>
	#include <fog_vertex>
#ifdef USE_TRANSMISSION
	vWorldPosition = worldPosition.xyz;
#endif
}`,ay=`#define STANDARD
#ifdef PHYSICAL
	#define IOR
	#define USE_SPECULAR
#endif
uniform vec3 diffuse;
uniform vec3 emissive;
uniform float roughness;
uniform float metalness;
uniform float opacity;
#ifdef IOR
	uniform float ior;
#endif
#ifdef USE_SPECULAR
	uniform float specularIntensity;
	uniform vec3 specularColor;
	#ifdef USE_SPECULAR_COLORMAP
		uniform sampler2D specularColorMap;
	#endif
	#ifdef USE_SPECULAR_INTENSITYMAP
		uniform sampler2D specularIntensityMap;
	#endif
#endif
#ifdef USE_CLEARCOAT
	uniform float clearcoat;
	uniform float clearcoatRoughness;
#endif
#ifdef USE_DIFFUSE_ROUGHNESS
	uniform float diffuseRoughness;
	#ifdef USE_DIFFUSE_ROUGHNESSMAP
		uniform sampler2D diffuseRoughnessMap;
	#endif
#endif
#ifdef USE_DISPERSION
	uniform float dispersion;
#endif
#ifdef USE_RETROREFLECTION
	uniform float retroreflectivity;
#endif
#ifdef USE_IRIDESCENCE
	uniform float iridescence;
	uniform float iridescenceIOR;
	uniform float iridescenceThicknessMinimum;
	uniform float iridescenceThicknessMaximum;
#endif
#ifdef USE_SHEEN
	uniform vec3 sheenColor;
	uniform float sheenRoughness;
	#ifdef USE_SHEEN_COLORMAP
		uniform sampler2D sheenColorMap;
	#endif
	#ifdef USE_SHEEN_ROUGHNESSMAP
		uniform sampler2D sheenRoughnessMap;
	#endif
#endif
#ifdef USE_ANISOTROPY
	uniform vec2 anisotropyVector;
	#ifdef USE_ANISOTROPYMAP
		uniform sampler2D anisotropyMap;
	#endif
#endif
varying vec3 vViewPosition;
#include <common>
#include <dithering_pars_fragment>
#include <color_pars_fragment>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <aomap_pars_fragment>
#include <lightmap_pars_fragment>
#include <emissivemap_pars_fragment>
#include <iridescence_fragment>
#include <envmap_common_pars_fragment>
#include <envmap_physical_pars_fragment>
#include <fog_pars_fragment>
#include <lights_pars_begin>
#include <normal_pars_fragment>
#include <lights_physical_pars_fragment>
#include <transmission_pars_fragment>
#include <shadowmap_pars_fragment>
#include <bumpmap_pars_fragment>
#include <normalmap_pars_fragment>
#include <clearcoat_pars_fragment>
#include <iridescence_pars_fragment>
#include <roughnessmap_pars_fragment>
#include <metalnessmap_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( diffuse, opacity );
	#include <clipping_planes_fragment>
	ReflectedLight reflectedLight = ReflectedLight( vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ) );
	vec3 totalEmissiveRadiance = emissive;
	#include <logdepthbuf_fragment>
	#include <map_fragment>
	#include <color_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	#include <roughnessmap_fragment>
	#include <metalnessmap_fragment>
	#include <normal_fragment_begin>
	#include <normal_fragment_maps>
	#include <clearcoat_normal_fragment_begin>
	#include <clearcoat_normal_fragment_maps>
	#include <emissivemap_fragment>
	#include <lights_physical_fragment>
	#include <lights_fragment_begin>
	#include <lights_fragment_maps>
	#include <lights_fragment_end>
	#include <aomap_fragment>
	vec3 totalDiffuse = reflectedLight.directDiffuse + reflectedLight.indirectDiffuse;
	vec3 totalSpecular = reflectedLight.directSpecular + reflectedLight.indirectSpecular;
	#include <transmission_fragment>
	vec3 outgoingLight = totalDiffuse + totalSpecular + totalEmissiveRadiance;
	#ifdef USE_SHEEN
 
		outgoingLight = outgoingLight + sheenSpecularDirect + sheenSpecularIndirect;
 
 	#endif
	#ifdef USE_CLEARCOAT
		float dotNVcc = saturate( dot( geometryClearcoatNormal, geometryViewDir ) );
		vec3 Fcc = F_Schlick( material.clearcoatF0, material.clearcoatF90, dotNVcc );
		outgoingLight = outgoingLight * ( 1.0 - material.clearcoat * Fcc ) + ( clearcoatSpecularDirect + clearcoatSpecularIndirect ) * material.clearcoat;
	#endif
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
	#include <premultiplied_alpha_fragment>
	#include <dithering_fragment>
}`,oy=`#define TOON
varying vec3 vViewPosition;
#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <displacementmap_pars_vertex>
#include <color_pars_vertex>
#include <fog_pars_vertex>
#include <normal_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <shadowmap_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	#include <color_vertex>
	#include <morphinstance_vertex>
	#include <morphcolor_vertex>
	#include <batching_vertex>
	#include <beginnormal_vertex>
	#include <morphnormal_vertex>
	#include <skinbase_vertex>
	#include <skinnormal_vertex>
	#include <defaultnormal_vertex>
	#include <normal_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <displacementmap_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	vViewPosition = - mvPosition.xyz;
	#include <worldpos_vertex>
	#include <shadowmap_vertex>
	#include <fog_vertex>
}`,ly=`#define TOON
uniform vec3 diffuse;
uniform vec3 emissive;
uniform float opacity;
#include <common>
#include <dithering_pars_fragment>
#include <color_pars_fragment>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <aomap_pars_fragment>
#include <lightmap_pars_fragment>
#include <emissivemap_pars_fragment>
#include <gradientmap_pars_fragment>
#include <fog_pars_fragment>
#include <bsdfs>
#include <lights_pars_begin>
#include <normal_pars_fragment>
#include <lights_toon_pars_fragment>
#include <shadowmap_pars_fragment>
#include <bumpmap_pars_fragment>
#include <normalmap_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( diffuse, opacity );
	#include <clipping_planes_fragment>
	ReflectedLight reflectedLight = ReflectedLight( vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ) );
	vec3 totalEmissiveRadiance = emissive;
	#include <logdepthbuf_fragment>
	#include <map_fragment>
	#include <color_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	#include <normal_fragment_begin>
	#include <normal_fragment_maps>
	#include <emissivemap_fragment>
	#include <lights_toon_fragment>
	#include <lights_fragment_begin>
	#include <lights_fragment_maps>
	#include <lights_fragment_end>
	#include <aomap_fragment>
	vec3 outgoingLight = reflectedLight.directDiffuse + reflectedLight.indirectDiffuse + totalEmissiveRadiance;
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
	#include <premultiplied_alpha_fragment>
	#include <dithering_fragment>
}`,cy=`uniform float size;
uniform float scale;
#include <common>
#include <color_pars_vertex>
#include <fog_pars_vertex>
#include <morphtarget_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
#ifdef USE_POINTS_UV
	varying vec2 vUv;
	uniform mat3 uvTransform;
#endif
void main() {
	#ifdef USE_POINTS_UV
		vUv = ( uvTransform * vec3( uv, 1 ) ).xy;
	#endif
	#include <color_vertex>
	#include <morphinstance_vertex>
	#include <morphcolor_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <project_vertex>
	gl_PointSize = size;
	#ifdef USE_SIZEATTENUATION
		bool isPerspective = isPerspectiveMatrix( projectionMatrix );
		if ( isPerspective ) gl_PointSize *= ( scale / - mvPosition.z );
	#endif
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	#include <worldpos_vertex>
	#include <fog_vertex>
}`,uy=`uniform vec3 diffuse;
uniform float opacity;
#include <common>
#include <color_pars_fragment>
#include <map_particle_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <fog_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( diffuse, opacity );
	#include <clipping_planes_fragment>
	vec3 outgoingLight = vec3( 0.0 );
	#include <logdepthbuf_fragment>
	#include <map_particle_fragment>
	#include <color_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	outgoingLight = diffuseColor.rgb;
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
	#include <premultiplied_alpha_fragment>
}`,hy=`#include <common>
#include <batching_pars_vertex>
#include <fog_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <shadowmap_pars_vertex>
void main() {
	#include <batching_vertex>
	#include <beginnormal_vertex>
	#include <morphinstance_vertex>
	#include <morphnormal_vertex>
	#include <skinbase_vertex>
	#include <skinnormal_vertex>
	#include <defaultnormal_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <worldpos_vertex>
	#include <shadowmap_vertex>
	#include <fog_vertex>
}`,dy=`uniform vec3 color;
uniform float opacity;
#include <common>
#include <fog_pars_fragment>
#include <bsdfs>
#include <lights_pars_begin>
#include <logdepthbuf_pars_fragment>
#include <shadowmap_pars_fragment>
#include <shadowmask_pars_fragment>
void main() {
	#include <logdepthbuf_fragment>
	gl_FragColor = vec4( color, opacity * ( 1.0 - getShadowMask() ) );
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
	#include <premultiplied_alpha_fragment>
}`,fy=`uniform float rotation;
uniform vec2 center;
#include <common>
#include <uv_pars_vertex>
#include <fog_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	vec4 mvPosition = modelViewMatrix[ 3 ];
	vec2 scale = vec2( length( modelMatrix[ 0 ].xyz ), length( modelMatrix[ 1 ].xyz ) );
	#ifndef USE_SIZEATTENUATION
		bool isPerspective = isPerspectiveMatrix( projectionMatrix );
		if ( isPerspective ) scale *= - mvPosition.z;
	#endif
	vec2 alignedPosition = ( position.xy - ( center - vec2( 0.5 ) ) ) * scale;
	vec2 rotatedPosition;
	rotatedPosition.x = cos( rotation ) * alignedPosition.x - sin( rotation ) * alignedPosition.y;
	rotatedPosition.y = sin( rotation ) * alignedPosition.x + cos( rotation ) * alignedPosition.y;
	mvPosition.xy += rotatedPosition;
	gl_Position = projectionMatrix * mvPosition;
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	#include <fog_vertex>
}`,py=`uniform vec3 diffuse;
uniform float opacity;
#include <common>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <fog_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( diffuse, opacity );
	#include <clipping_planes_fragment>
	vec3 outgoingLight = vec3( 0.0 );
	#include <logdepthbuf_fragment>
	#include <map_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	outgoingLight = diffuseColor.rgb;
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
}`,Je={alphahash_fragment:Um,alphahash_pars_fragment:Om,alphamap_fragment:Fm,alphamap_pars_fragment:Bm,alphatest_fragment:zm,alphatest_pars_fragment:Hm,aomap_fragment:Gm,aomap_pars_fragment:Vm,batching_pars_vertex:Wm,batching_vertex:Xm,begin_vertex:Km,beginnormal_vertex:qm,bsdfs:Ym,iridescence_fragment:$m,bumpmap_pars_fragment:Zm,clipping_planes_fragment:Jm,clipping_planes_pars_fragment:jm,clipping_planes_pars_vertex:Qm,clipping_planes_vertex:e0,color_fragment:t0,color_pars_fragment:n0,color_pars_vertex:i0,color_vertex:s0,common:r0,defaultnormal_vertex:a0,displacementmap_pars_vertex:o0,displacementmap_vertex:l0,emissivemap_fragment:c0,emissivemap_pars_fragment:u0,colorspace_fragment:h0,colorspace_pars_fragment:d0,envmap_fragment:f0,envmap_common_pars_fragment:p0,envmap_pars_fragment:m0,envmap_pars_vertex:g0,envmap_physical_pars_fragment:A0,envmap_vertex:y0,fog_vertex:v0,fog_pars_vertex:x0,fog_fragment:_0,fog_pars_fragment:b0,gradientmap_pars_fragment:M0,lightmap_pars_fragment:S0,lights_lambert_fragment:E0,lights_lambert_pars_fragment:T0,lights_pars_begin:w0,lights_toon_fragment:R0,lights_toon_pars_fragment:C0,lights_phong_fragment:P0,lights_phong_pars_fragment:I0,lights_physical_fragment:k0,lights_physical_pars_fragment:L0,lights_fragment_begin:N0,lights_fragment_maps:D0,lights_fragment_end:U0,lightprobes_pars_fragment:O0,logdepthbuf_fragment:F0,logdepthbuf_pars_fragment:B0,logdepthbuf_pars_vertex:z0,logdepthbuf_vertex:H0,map_fragment:G0,map_pars_fragment:V0,map_particle_fragment:W0,map_particle_pars_fragment:X0,metalnessmap_fragment:K0,metalnessmap_pars_fragment:q0,morphinstance_vertex:Y0,morphcolor_vertex:$0,morphnormal_vertex:Z0,morphtarget_pars_vertex:J0,morphtarget_vertex:j0,normal_fragment_begin:Q0,normal_fragment_maps:eg,normal_pars_fragment:tg,normal_pars_vertex:ng,normal_vertex:ig,normalmap_pars_fragment:sg,clearcoat_normal_fragment_begin:rg,clearcoat_normal_fragment_maps:ag,clearcoat_pars_fragment:og,iridescence_pars_fragment:lg,opaque_fragment:cg,packing:ug,premultiplied_alpha_fragment:hg,project_vertex:dg,dithering_fragment:fg,dithering_pars_fragment:pg,roughnessmap_fragment:mg,roughnessmap_pars_fragment:gg,shadowmap_pars_fragment:yg,shadowmap_pars_vertex:vg,shadowmap_vertex:xg,shadowmask_pars_fragment:_g,skinbase_vertex:bg,skinning_pars_vertex:Mg,skinning_vertex:Sg,skinnormal_vertex:Eg,specularmap_fragment:Tg,specularmap_pars_fragment:wg,tonemapping_fragment:Ag,tonemapping_pars_fragment:Rg,transmission_fragment:Cg,transmission_pars_fragment:Pg,uv_pars_fragment:Ig,uv_pars_vertex:kg,uv_vertex:Lg,worldpos_vertex:Ng,background_vert:Dg,background_frag:Ug,backgroundCube_vert:Og,backgroundCube_frag:Fg,cube_vert:Bg,cube_frag:zg,depth_vert:Hg,depth_frag:Gg,distance_vert:Vg,distance_frag:Wg,equirect_vert:Xg,equirect_frag:Kg,linedashed_vert:qg,linedashed_frag:Yg,meshbasic_vert:$g,meshbasic_frag:Zg,meshlambert_vert:Jg,meshlambert_frag:jg,meshmatcap_vert:Qg,meshmatcap_frag:ey,meshnormal_vert:ty,meshnormal_frag:ny,meshphong_vert:iy,meshphong_frag:sy,meshphysical_vert:ry,meshphysical_frag:ay,meshtoon_vert:oy,meshtoon_frag:ly,points_vert:cy,points_frag:uy,shadow_vert:hy,shadow_frag:dy,sprite_vert:fy,sprite_frag:py},ga=class extends pn{constructor(e=1,t={}){super(e,e,t),this.isWebGLCubeRenderTarget=!0;let n={width:e,height:e,depth:1},s=[n,n,n,n,n,n];this.texture=new Br(s),this._setTextureOptions(t),this.texture.isRenderTargetTexture=!0}fromEquirectangularTexture(e,t){this.texture.type=t.type,this.texture.colorSpace=t.colorSpace,this.texture.generateMipmaps=t.generateMipmaps,this.texture.minFilter=t.minFilter,this.texture.magFilter=t.magFilter;let n={uniforms:{tEquirect:{value:null}},vertexShader:`

				varying vec3 vWorldDirection;

				vec3 transformDirection( in vec3 dir, in mat4 matrix ) {

					return normalize( ( matrix * vec4( dir, 0.0 ) ).xyz );

				}

				void main() {

					vWorldDirection = transformDirection( position, modelMatrix );

					#include <begin_vertex>
					#include <project_vertex>

				}
			`,fragmentShader:`

				uniform sampler2D tEquirect;

				varying vec3 vWorldDirection;

				#include <common>

				void main() {

					vec3 direction = normalize( vWorldDirection );

					vec2 sampleUV = equirectUv( direction );

					gl_FragColor = texture2D( tEquirect, sampleUV );

				}
			`},s=new cn(5,5,5),r=new $n({name:"CubemapFromEquirect",uniforms:cs(n.uniforms),vertexShader:n.vertexShader,fragmentShader:n.fragmentShader,side:sn,blending:ss});r.uniforms.tEquirect.value=t;let a=new ft(s,r),o=t.minFilter;return t.minFilter===os&&(t.minFilter=en),new Ks(1,10,this).update(e,a),t.minFilter=o,a.geometry.dispose(),a.material.dispose(),this}clear(e,t=!0,n=!0,s=!0){let r=e.getRenderTarget();for(let a=0;a<6;a++)e.setRenderTarget(this,a),e.clear(t,n,s);e.setRenderTarget(r)}},Wl=class{constructor(e,t){this._renderer=e,this._name=t,this._cubeCamera=new Ks(1,10,null),this._boxMesh=new ft(new cn(5,5,5),null),this._cubemapMaterial=null,this._equirectMaterial=null}fromTexture(e,t){let n;return e.mapping===pi||e.mapping===Di?(this._cubemapMaterial===null&&(this._cubemapMaterial=ff(this._name)),n=this._cubemapMaterial,n.uniforms.flipEnvMap.value=e.isRenderTargetTexture===!1?-1:1):(this._equirectMaterial===null&&(this._equirectMaterial=df(this._name)),n=this._equirectMaterial),n.uniforms.envMap.value=e,this.render(t,0,n),t}render(e,t,n){let s=this._boxMesh,r=this._cubeCamera;s.material=n,r.renderTarget=e,r.activeMipmapLevel=t;let a=e.width>>t;e.viewport.set(0,0,a,a),r.update(this._renderer,s),e.viewport.set(0,0,e.width,e.height)}compileCubemapShader(){this._cubemapMaterial===null&&(this._cubemapMaterial=ff(this._name),this._compileMaterial(this._cubemapMaterial))}compileEquirectangularShader(){this._equirectMaterial===null&&(this._equirectMaterial=df(this._name),this._compileMaterial(this._equirectMaterial))}dispose(){this._cubemapMaterial!==null&&this._cubemapMaterial.dispose(),this._equirectMaterial!==null&&this._equirectMaterial.dispose(),this._boxMesh.geometry.dispose()}_compileMaterial(e){this._boxMesh.material=e,this._renderer.compile(this._boxMesh,this._cubeCamera.children[0])}};function Xl(i,e,t){return new ga(i,{minFilter:os,generateMipmaps:e,type:Nn,colorSpace:Rr,depthBuffer:t})}function Qs(i,e,t){return new $n({name:i,uniforms:e,vertexShader:Je.cube_vert,fragmentShader:t,side:sn,blending:ss,depthTest:!1,depthWrite:!1})}function df(i){return Qs(i+"EquirectangularToCubemap",{envMap:{value:null}},`

		varying vec3 vWorldDirection;

		uniform sampler2D envMap;

		#include <common>

		void main() {

			// Average four subpixel samples to preserve small, bright features.
			vec3 direction = normalize( vWorldDirection );
			vec3 dx = dFdx( direction ) * 0.25;
			vec3 dy = dFdy( direction ) * 0.25;

			vec3 color = textureLod( envMap, equirectUv( normalize( direction - dx - dy ) ), 0.0 ).rgb;
			color += textureLod( envMap, equirectUv( normalize( direction + dx - dy ) ), 0.0 ).rgb;
			color += textureLod( envMap, equirectUv( normalize( direction - dx + dy ) ), 0.0 ).rgb;
			color += textureLod( envMap, equirectUv( normalize( direction + dx + dy ) ), 0.0 ).rgb;
			gl_FragColor = vec4( color * 0.25, 1.0 );

		}
	`)}function ff(i){return Qs(i+"CubemapToCubemap",{envMap:{value:null},flipEnvMap:{value:-1}},`

		varying vec3 vWorldDirection;

		uniform samplerCube envMap;
		uniform float flipEnvMap;

		void main() {

			gl_FragColor = vec4( textureLod( envMap, vec3( flipEnvMap * vWorldDirection.x, vWorldDirection.yz ), 0.0 ).rgb, 1.0 );

		}
	`)}var my=256,pf=256,gy=512,Gu=class{constructor(e){this._cubeMapGenerator=new Wl(e,"BackgroundBlur"),this._sourceTarget=null,this._blurMaterial=null}fromTexture(e,t,n=null){let s=t*9-1,r=(s<0?Math.max(s+1,0):Math.pow(2,s))/64,a=Math.min(Math.max(zl(6/r),16),my),o=Math.min(2*a,pf),l=2/o,c=2/a,u=Math.max(Math.sqrt(Math.max(r*r-c*c/3-l*l/6,0)),.25*c);n!==null&&n.width!==a&&(n.dispose(),n=null),n===null&&(n=Xl(a,!1,!1),n.texture.minFilter=en);let h=this._getSourceTarget(e);this._blurMaterial===null&&(this._blurMaterial=yy());let d=this._blurMaterial.uniforms;return d.envMap.value=h.texture,d.falloff.value=-.5/(u*u),d.level.value=Math.log2(h.width/o),d.sourceSize.value=o,d.radius.value=a>16?Math.ceil(4*u/l):0,this._cubeMapGenerator.render(n,0,this._blurMaterial),n}dispose(){this._sourceTarget!==null&&this._sourceTarget.dispose(),this._blurMaterial!==null&&this._blurMaterial.dispose(),this._cubeMapGenerator.dispose()}_getSourceTarget(e){let t=e.image,s=e.mapping===pi||e.mapping===Di?t[0].width||t[0].image.width:t.width/8,r=Math.min(Math.max(zl(s),pf),gy);return this._sourceTarget!==null&&this._sourceTarget.width!==r&&(this._sourceTarget.dispose(),this._sourceTarget=null),this._sourceTarget===null&&(this._sourceTarget=Xl(r,!0,!1)),this._cubeMapGenerator.fromTexture(e,this._sourceTarget),this._sourceTarget}};function yy(){return Qs("BackgroundBlur",{envMap:{value:null},falloff:{value:0},level:{value:0},sourceSize:{value:0},radius:{value:0}},`

		#include <common>

		uniform samplerCube envMap;
		uniform float falloff;
		uniform float level;
		uniform int sourceSize;
		uniform int radius;

		varying vec3 vWorldDirection;

		// The texels of a cube map get smaller towards the edges of a face.
		// Taps read a coarser level there, so that they do not skip texels.
		vec3 sampleSource( vec3 tap ) {

			vec3 a = abs( tap );

			float m = max( a.x, max( a.y, a.z ) );

			return textureLod( envMap, tap, m < 1.0 ? level - 2.0 * log2( m ) : level ).rgb;

		}

		void main() {

			vec3 direction = normalize( vWorldDirection );
			float spacing = 2.0 / float( sourceSize );
			vec3 color = vec3( 0.0 );
			float weightSum = 0.0;

			if ( radius > 0 ) {

				vec3 up = abs( direction.z ) < 0.999 ? vec3( 0.0, 0.0, 1.0 ) : vec3( 1.0, 0.0, 0.0 );
				vec3 tangent = normalize( cross( up, direction ) );
				vec3 bitangent = cross( direction, tangent );

				// Weight tangent-plane taps by angular Gaussian and solid angle.
				// Uniform bounds prevent loop unrolling.
				int radius2 = radius * radius;

				for ( int i = - radius; i <= radius; i ++ ) {

					int jMax = int( sqrt( float( radius2 - i * i ) + 0.5 ) );
					float ox = float( i ) * spacing;
					vec3 row = direction + ox * tangent;

					for ( int j = 0; j <= jMax; j ++ ) {

						float oy = float( j ) * spacing;
						float r2 = ox * ox + oy * oy;
						float theta = atan( sqrt( r2 ) );
						float invR = inversesqrt( 1.0 + r2 );
						float weight = exp( falloff * theta * theta ) * invR * invR * invR;
						vec3 dy = oy * bitangent;

						color += weight * sampleSource( row + dy );
						weightSum += weight;

						// Mirrored taps share Gaussian and solid angle weights.
						if ( j > 0 ) {

							color += weight * sampleSource( row - dy );
							weightSum += weight;

						}

					}

				}

			} else {

				// Wide blurs pair every texel of the source with its antipode.
				for ( int axis = 0; axis < 3; axis ++ ) {

					for ( int y = 0; y < sourceSize; y ++ ) {

						for ( int x = 0; x < sourceSize; x ++ ) {

							vec2 st = ( vec2( float( x ), float( y ) ) + 0.5 ) * spacing - 1.0;

							vec3 d = axis == 0 ? vec3( 1.0, st ) : axis == 1 ? vec3( st.x, 1.0, st.y ) : vec3( st, 1.0 );
							float r2 = dot( d, d );
							float solidAngle = inversesqrt( r2 * r2 * r2 );
							float theta = acos( clamp( dot( direction, d * inversesqrt( r2 ) ), - 1.0, 1.0 ) );
							float weight = exp( falloff * theta * theta ) * solidAngle;

							color += weight * textureLod( envMap, d, level ).rgb;
							weightSum += weight;

							theta = PI - theta;
							weight = exp( falloff * theta * theta ) * solidAngle;

							color += weight * textureLod( envMap, - d, level ).rgb;
							weightSum += weight;

						}

					}

				}

			}

			gl_FragColor = vec4( color / weightSum, 1.0 );

		}
	`)}var Me={common:{diffuse:{value:new Ze(16777215)},opacity:{value:1},map:{value:null},mapTransform:{value:new Xe},alphaMap:{value:null},alphaMapTransform:{value:new Xe},alphaTest:{value:0}},specularmap:{specularMap:{value:null},specularMapTransform:{value:new Xe}},envmap:{envMap:{value:null},envMapRotation:{value:new Xe},reflectivity:{value:1},ior:{value:1.5},refractionRatio:{value:.98},dfgLUT:{value:null}},aomap:{aoMap:{value:null},aoMapIntensity:{value:1},aoMapTransform:{value:new Xe}},lightmap:{lightMap:{value:null},lightMapIntensity:{value:1},lightMapTransform:{value:new Xe}},bumpmap:{bumpMap:{value:null},bumpMapTransform:{value:new Xe},bumpScale:{value:1}},normalmap:{normalMap:{value:null},normalMapTransform:{value:new Xe},normalScale:{value:new ne(1,1)}},displacementmap:{displacementMap:{value:null},displacementMapTransform:{value:new Xe},displacementScale:{value:1},displacementBias:{value:0}},emissivemap:{emissiveMap:{value:null},emissiveMapTransform:{value:new Xe}},metalnessmap:{metalnessMap:{value:null},metalnessMapTransform:{value:new Xe}},roughnessmap:{roughnessMap:{value:null},roughnessMapTransform:{value:new Xe}},gradientmap:{gradientMap:{value:null}},fog:{fogDensity:{value:25e-5},fogNear:{value:1},fogFar:{value:2e3},fogColor:{value:new Ze(16777215)}},lights:{ambientLightColor:{value:[]},sunLights:{value:[],properties:{direction:{},color:{}}},sunLightShadows:{value:[],properties:{shadowIntensity:1,shadowBias:{},shadowNormalBias:{},shadowRadius:{},shadowMapSize:{}}},sunShadowMatrix:{value:[]},sunShadowCascade:{value:[]},directionalLights:{value:[],properties:{direction:{},color:{}}},directionalLightShadows:{value:[],properties:{shadowIntensity:1,shadowBias:{},shadowNormalBias:{},shadowRadius:{},shadowMapSize:{}}},directionalShadowMatrix:{value:[]},spotLights:{value:[],properties:{color:{},position:{},direction:{},distance:{},coneCos:{},penumbraCos:{},decay:{}}},spotLightShadows:{value:[],properties:{shadowIntensity:1,shadowBias:{},shadowNormalBias:{},shadowRadius:{},shadowMapSize:{}}},spotLightMap:{value:[]},spotLightMatrix:{value:[]},pointLights:{value:[],properties:{color:{},position:{},decay:{},distance:{}}},pointLightShadows:{value:[],properties:{shadowIntensity:1,shadowBias:{},shadowNormalBias:{},shadowRadius:{},shadowMapSize:{},shadowCameraNear:{},shadowCameraFar:{}}},pointShadowMatrix:{value:[]},hemisphereLights:{value:[],properties:{direction:{},skyColor:{},groundColor:{}}},rectAreaLights:{value:[],properties:{color:{},position:{},width:{},height:{}}},ltc_1:{value:null},ltc_2:{value:null},probesSH:{value:[]},probesMin:{value:[]},probesMax:{value:[]},probesResolution:{value:[]},probesIntensity:{value:[]}},points:{diffuse:{value:new Ze(16777215)},opacity:{value:1},size:{value:1},scale:{value:1},map:{value:null},alphaMap:{value:null},alphaMapTransform:{value:new Xe},alphaTest:{value:0},uvTransform:{value:new Xe}},sprite:{diffuse:{value:new Ze(16777215)},opacity:{value:1},center:{value:new ne(.5,.5)},rotation:{value:0},map:{value:null},mapTransform:{value:new Xe},alphaMap:{value:null},alphaMapTransform:{value:new Xe},alphaTest:{value:0}}},Qn={basic:{uniforms:Jt([Me.common,Me.specularmap,Me.envmap,Me.aomap,Me.lightmap,Me.fog]),vertexShader:Je.meshbasic_vert,fragmentShader:Je.meshbasic_frag},lambert:{uniforms:Jt([Me.common,Me.specularmap,Me.envmap,Me.aomap,Me.lightmap,Me.emissivemap,Me.bumpmap,Me.normalmap,Me.displacementmap,Me.fog,Me.lights,{emissive:{value:new Ze(0)},envMapIntensity:{value:1}}]),vertexShader:Je.meshlambert_vert,fragmentShader:Je.meshlambert_frag},phong:{uniforms:Jt([Me.common,Me.specularmap,Me.envmap,Me.aomap,Me.lightmap,Me.emissivemap,Me.bumpmap,Me.normalmap,Me.displacementmap,Me.fog,Me.lights,{emissive:{value:new Ze(0)},specular:{value:new Ze(1118481)},shininess:{value:30},envMapIntensity:{value:1}}]),vertexShader:Je.meshphong_vert,fragmentShader:Je.meshphong_frag},standard:{uniforms:Jt([Me.common,Me.envmap,Me.aomap,Me.lightmap,Me.emissivemap,Me.bumpmap,Me.normalmap,Me.displacementmap,Me.roughnessmap,Me.metalnessmap,Me.fog,Me.lights,{emissive:{value:new Ze(0)},roughness:{value:1},metalness:{value:0},envMapIntensity:{value:1}}]),vertexShader:Je.meshphysical_vert,fragmentShader:Je.meshphysical_frag},toon:{uniforms:Jt([Me.common,Me.aomap,Me.lightmap,Me.emissivemap,Me.bumpmap,Me.normalmap,Me.displacementmap,Me.gradientmap,Me.fog,Me.lights,{emissive:{value:new Ze(0)}}]),vertexShader:Je.meshtoon_vert,fragmentShader:Je.meshtoon_frag},matcap:{uniforms:Jt([Me.common,Me.bumpmap,Me.normalmap,Me.displacementmap,Me.fog,{matcap:{value:null}}]),vertexShader:Je.meshmatcap_vert,fragmentShader:Je.meshmatcap_frag},points:{uniforms:Jt([Me.points,Me.fog]),vertexShader:Je.points_vert,fragmentShader:Je.points_frag},dashed:{uniforms:Jt([Me.common,Me.fog,{scale:{value:1},dashSize:{value:1},totalSize:{value:2}}]),vertexShader:Je.linedashed_vert,fragmentShader:Je.linedashed_frag},depth:{uniforms:Jt([Me.common,Me.displacementmap]),vertexShader:Je.depth_vert,fragmentShader:Je.depth_frag},normal:{uniforms:Jt([Me.common,Me.bumpmap,Me.normalmap,Me.displacementmap,{opacity:{value:1}}]),vertexShader:Je.meshnormal_vert,fragmentShader:Je.meshnormal_frag},sprite:{uniforms:Jt([Me.sprite,Me.fog]),vertexShader:Je.sprite_vert,fragmentShader:Je.sprite_frag},background:{uniforms:{uvTransform:{value:new Xe},t2D:{value:null},backgroundIntensity:{value:1}},vertexShader:Je.background_vert,fragmentShader:Je.background_frag},backgroundCube:{uniforms:{envMap:{value:null},backgroundBlurriness:{value:0},backgroundIntensity:{value:1},backgroundRotation:{value:new Xe}},vertexShader:Je.backgroundCube_vert,fragmentShader:Je.backgroundCube_frag},cube:{uniforms:{tCube:{value:null},tFlip:{value:-1},opacity:{value:1}},vertexShader:Je.cube_vert,fragmentShader:Je.cube_frag},equirect:{uniforms:{tEquirect:{value:null}},vertexShader:Je.equirect_vert,fragmentShader:Je.equirect_frag},distance:{uniforms:Jt([Me.common,Me.displacementmap,{referencePosition:{value:new P},nearDistance:{value:1},farDistance:{value:1e3}}]),vertexShader:Je.distance_vert,fragmentShader:Je.distance_frag},shadow:{uniforms:Jt([Me.lights,Me.fog,{color:{value:new Ze(0)},opacity:{value:1}}]),vertexShader:Je.shadow_vert,fragmentShader:Je.shadow_frag}};Qn.physical={uniforms:Jt([Qn.standard.uniforms,{clearcoat:{value:0},clearcoatMap:{value:null},clearcoatMapTransform:{value:new Xe},clearcoatNormalMap:{value:null},clearcoatNormalMapTransform:{value:new Xe},clearcoatNormalScale:{value:new ne(1,1)},clearcoatRoughness:{value:0},clearcoatRoughnessMap:{value:null},clearcoatRoughnessMapTransform:{value:new Xe},diffuseRoughness:{value:0},diffuseRoughnessMap:{value:null},diffuseRoughnessMapTransform:{value:new Xe},dispersion:{value:0},retroreflectivity:{value:0},iridescence:{value:0},iridescenceMap:{value:null},iridescenceMapTransform:{value:new Xe},iridescenceIOR:{value:1.3},iridescenceThicknessMinimum:{value:100},iridescenceThicknessMaximum:{value:400},iridescenceThicknessMap:{value:null},iridescenceThicknessMapTransform:{value:new Xe},sheen:{value:0},sheenColor:{value:new Ze(0)},sheenColorMap:{value:null},sheenColorMapTransform:{value:new Xe},sheenRoughness:{value:1},sheenRoughnessMap:{value:null},sheenRoughnessMapTransform:{value:new Xe},transmission:{value:0},transmissionMap:{value:null},transmissionMapTransform:{value:new Xe},transmissionSamplerSize:{value:new ne},transmissionSamplerMap:{value:null},thickness:{value:0},thicknessMap:{value:null},thicknessMapTransform:{value:new Xe},attenuationDistance:{value:0},attenuationColor:{value:new Ze(0)},specularColor:{value:new Ze(1,1,1)},specularColorMap:{value:null},specularColorMapTransform:{value:new Xe},specularIntensity:{value:1},specularIntensityMap:{value:null},specularIntensityMapTransform:{value:new Xe},anisotropyVector:{value:new ne},anisotropyMap:{value:null},anisotropyMapTransform:{value:new Xe}}]),vertexShader:Je.meshphysical_vert,fragmentShader:Je.meshphysical_frag};var Gl={r:0,b:0,g:0},vy=new gt,Nf=new Xe;Nf.set(-1,0,0,0,1,0,0,0,1);function xy(i,e,t,n,s,r){let a=new Ze(0),o=s===!0?0:1,l,c,u=null,h=0,d=null,f=new WeakMap,g=null;function y(w){let S=w.isScene===!0?w.background:null;if(S&&S.isTexture){let v=S.mapping;(v===pi||v===Di||v===as||v===aa)&&w.backgroundBlurriness>0&&S.isPMREMTexture===!1?S=m(w):S=e.get(S)}return S}function m(w){let S=w.background,v=f.get(w);v===void 0&&(v={texture:null,version:0,blurriness:0,renderTarget:null,onTextureDispose:function(){v.texture.removeEventListener("dispose",v.onTextureDispose),v.texture=null,v.renderTarget.dispose(),v.renderTarget=null}},f.set(w,v));let E=w.backgroundBlurriness;if(v.texture!==S||v.version!==S.pmremVersion||v.blurriness!==E){let k=S.image;if(!(k&&(S.isCubeTexture===!0?k.length===6&&k.includes(void 0)===!1:k.height>0)))return null;g===null&&(g=new Gu(i)),v.renderTarget=g.fromTexture(S,E,v.renderTarget),v.texture!==S&&(v.texture!==null&&v.texture.removeEventListener("dispose",v.onTextureDispose),S.addEventListener("dispose",v.onTextureDispose),v.texture=S),v.version=S.pmremVersion,v.blurriness=E}return v.renderTarget.texture}function p(w){let S=!1,v=y(w);v===null?T(a,o):v&&v.isColor&&(T(v,1),S=!0);let E=i.xr.getEnvironmentBlendMode();E==="additive"?t.buffers.color.setClear(0,0,0,1,r):E==="alpha-blend"&&t.buffers.color.setClear(0,0,0,0,r),(i.autoClear||S)&&(t.buffers.depth.setTest(!0),t.buffers.depth.setMask(!0),t.buffers.color.setMask(!0),i.clear(i.autoClearColor,i.autoClearDepth,i.autoClearStencil))}function x(w,S){let v=y(S);v&&v.isCubeTexture?(c===void 0&&(c=new ft(new cn(1,1,1),new $n({name:"BackgroundCubeMaterial",uniforms:cs(Qn.backgroundCube.uniforms),vertexShader:Qn.backgroundCube.vertexShader,fragmentShader:Qn.backgroundCube.fragmentShader,side:sn,depthTest:!1,depthWrite:!1,fog:!1,allowOverride:!1})),c.geometry.deleteAttribute("normal"),c.geometry.deleteAttribute("uv"),c.onBeforeRender=function(E,k,R){this.matrixWorld.copyPosition(R.matrixWorld)},Object.defineProperty(c.material,"envMap",{get:function(){return this.uniforms.envMap.value}}),n.update(c)),c.material.uniforms.envMap.value=v,c.material.uniforms.backgroundBlurriness.value=S.backgroundBlurriness,c.material.uniforms.backgroundIntensity.value=S.backgroundIntensity,c.material.uniforms.backgroundRotation.value.setFromMatrix4(vy.makeRotationFromEuler(S.backgroundRotation)).transpose(),v.isRenderTargetTexture===!1&&c.material.uniforms.backgroundRotation.value.premultiply(Nf),c.material.toneMapped=at.getTransfer(v.colorSpace)!==ht,(u!==v||h!==v.version||d!==i.toneMapping)&&(c.material.needsUpdate=!0,u=v,h=v.version,d=i.toneMapping),c.layers.enableAll(),w.unshift(c,c.geometry,c.material,0,0,null)):v&&v.isTexture&&(l===void 0&&(l=new ft(new _n(2,2),new $n({name:"BackgroundMaterial",uniforms:cs(Qn.background.uniforms),vertexShader:Qn.background.vertexShader,fragmentShader:Qn.background.fragmentShader,side:Ni,depthTest:!1,depthWrite:!1,fog:!1,allowOverride:!1})),l.geometry.deleteAttribute("normal"),Object.defineProperty(l.material,"map",{get:function(){return this.uniforms.t2D.value}}),n.update(l)),l.material.uniforms.t2D.value=v,l.material.uniforms.backgroundIntensity.value=S.backgroundIntensity,l.material.toneMapped=at.getTransfer(v.colorSpace)!==ht,v.matrixAutoUpdate===!0&&v.updateMatrix(),l.material.uniforms.uvTransform.value.copy(v.matrix),(u!==v||h!==v.version||d!==i.toneMapping)&&(l.material.needsUpdate=!0,u=v,h=v.version,d=i.toneMapping),l.layers.enableAll(),w.unshift(l,l.geometry,l.material,0,0,null))}function T(w,S){w.getRGB(Gl,Iu(i)),t.buffers.color.setClear(Gl.r,Gl.g,Gl.b,S,r)}function M(){c!==void 0&&(c.geometry.dispose(),c.material.dispose(),c=void 0),l!==void 0&&(l.geometry.dispose(),l.material.dispose(),l=void 0),f=new WeakMap,g!==null&&(g.dispose(),g=null)}return{getClearColor:function(){return a},setClearColor:function(w,S=1){a.set(w),o=S,T(a,o)},getClearAlpha:function(){return o},setClearAlpha:function(w){o=w,T(a,o)},render:p,addToRenderList:x,dispose:M}}function _y(i,e){let t=i.getParameter(i.MAX_VERTEX_ATTRIBS),n={},s=d(null),r=s,a=!1;function o(D,O,I,U,F){let X=!1,B=h(D,U,I,O);r!==B&&(r=B,c(r.object)),X=f(D,U,I,F),X&&g(D,U,I,F),F!==null&&e.update(F,i.ELEMENT_ARRAY_BUFFER),(X||a)&&(a=!1,M(D,O,I,U),F!==null&&i.bindBuffer(i.ELEMENT_ARRAY_BUFFER,e.get(F).buffer))}function l(){return i.createVertexArray()}function c(D){return i.bindVertexArray(D)}function u(D){return i.deleteVertexArray(D)}function h(D,O,I,U){let F=U.wireframe===!0,X=n[O.id];X===void 0&&(X={},n[O.id]=X);let B=D.isInstancedMesh===!0?D.id:0,j=X[B];j===void 0&&(j={},X[B]=j);let W=j[I.id];W===void 0&&(W={},j[I.id]=W);let ee=W[F];return ee===void 0&&(ee=d(l()),W[F]=ee),ee}function d(D){let O=[],I=[],U=[];for(let F=0;F<t;F++)O[F]=0,I[F]=0,U[F]=0;return{geometry:null,program:null,wireframe:!1,newAttributes:O,enabledAttributes:I,attributeDivisors:U,object:D,attributes:{},index:null}}function f(D,O,I,U){let F=r.attributes,X=O.attributes,B=0,j=I.getAttributes();for(let W in j)if(j[W].location>=0){let oe=F[W],Ee=X[W];if(Ee===void 0&&(W==="instanceMatrix"&&D.instanceMatrix&&(Ee=D.instanceMatrix),W==="instanceColor"&&D.instanceColor&&(Ee=D.instanceColor)),oe===void 0||oe.attribute!==Ee||Ee&&oe.data!==Ee.data)return!0;B++}return r.attributesNum!==B||r.index!==U}function g(D,O,I,U){let F={},X=O.attributes,B=0,j=I.getAttributes();for(let W in j)if(j[W].location>=0){let oe=X[W];oe===void 0&&(W==="instanceMatrix"&&D.instanceMatrix&&(oe=D.instanceMatrix),W==="instanceColor"&&D.instanceColor&&(oe=D.instanceColor));let Ee={};Ee.attribute=oe,oe&&oe.data&&(Ee.data=oe.data),F[W]=Ee,B++}r.attributes=F,r.attributesNum=B,r.index=U}function y(){let D=r.newAttributes;for(let O=0,I=D.length;O<I;O++)D[O]=0}function m(D){p(D,0)}function p(D,O){let I=r.newAttributes,U=r.enabledAttributes,F=r.attributeDivisors;I[D]=1,U[D]===0&&(i.enableVertexAttribArray(D),U[D]=1),F[D]!==O&&(i.vertexAttribDivisor(D,O),F[D]=O)}function x(){let D=r.newAttributes,O=r.enabledAttributes;for(let I=0,U=O.length;I<U;I++)O[I]!==D[I]&&(i.disableVertexAttribArray(I),O[I]=0)}function T(D,O,I,U,F,X,B){B===!0?i.vertexAttribIPointer(D,O,I,F,X):i.vertexAttribPointer(D,O,I,U,F,X)}function M(D,O,I,U){y();let F=U.attributes,X=I.getAttributes(),B=O.defaultAttributeValues;for(let j in X){let W=X[j];if(W.location>=0){let ee=F[j];if(ee===void 0&&(j==="instanceMatrix"&&D.instanceMatrix&&(ee=D.instanceMatrix),j==="instanceColor"&&D.instanceColor&&(ee=D.instanceColor)),ee!==void 0){let oe=ee.normalized,Ee=ee.itemSize,Ke=e.get(ee);if(Ke===void 0)continue;let Y=Ke.buffer,ve=Ke.type,we=Ke.bytesPerElement,Ue=ve===i.INT||ve===i.UNSIGNED_INT||ee.gpuType===sl;if(ee.isInterleavedBufferAttribute){let xe=ee.data,Oe=xe.isInterleavedBuffer===!0?xe.stride:xe.itemSize,Mt=ee.offset;if(xe.isInstancedInterleavedBuffer||xe.isInstancedBufferAttribute){for(let Be=0;Be<W.locationSize;Be++)p(W.location+Be,xe.meshPerAttribute);D.isInstancedMesh!==!0&&U._maxInstanceCount===void 0&&(U._maxInstanceCount=xe.meshPerAttribute*xe.count)}else for(let Be=0;Be<W.locationSize;Be++)m(W.location+Be);i.bindBuffer(i.ARRAY_BUFFER,Y);for(let Be=0;Be<W.locationSize;Be++)T(W.location+Be,Ee/W.locationSize,ve,oe,Oe*we,(Mt+Ee/W.locationSize*Be)*we,Ue)}else{if(ee.isInstancedBufferAttribute){for(let xe=0;xe<W.locationSize;xe++)p(W.location+xe,ee.meshPerAttribute);D.isInstancedMesh!==!0&&U._maxInstanceCount===void 0&&(U._maxInstanceCount=ee.meshPerAttribute*ee.count)}else for(let xe=0;xe<W.locationSize;xe++)m(W.location+xe);i.bindBuffer(i.ARRAY_BUFFER,Y);for(let xe=0;xe<W.locationSize;xe++)T(W.location+xe,Ee/W.locationSize,ve,oe,Ee*we,Ee/W.locationSize*xe*we,Ue)}}else if(B!==void 0){let oe=B[j];if(oe!==void 0)switch(oe.length){case 2:i.vertexAttrib2fv(W.location,oe);break;case 3:i.vertexAttrib3fv(W.location,oe);break;case 4:i.vertexAttrib4fv(W.location,oe);break;default:i.vertexAttrib1fv(W.location,oe)}}}}x()}function w(){k();for(let D in n){let O=n[D];for(let I in O){let U=O[I];for(let F in U){let X=U[F];for(let B in X)u(X[B].object),delete X[B];delete U[F]}}delete n[D]}}function S(D){if(n[D.id]===void 0)return;let O=n[D.id];for(let I in O){let U=O[I];for(let F in U){let X=U[F];for(let B in X)u(X[B].object),delete X[B];delete U[F]}}delete n[D.id]}function v(D){for(let O in n){let I=n[O];for(let U in I){let F=I[U];if(F[D.id]===void 0)continue;let X=F[D.id];for(let B in X)u(X[B].object),delete X[B];delete F[D.id]}}}function E(D){for(let O in n){let I=n[O],U=D.isInstancedMesh===!0?D.id:0,F=I[U];if(F!==void 0){for(let X in F){let B=F[X];for(let j in B)u(B[j].object),delete B[j];delete F[X]}delete I[U],Object.keys(I).length===0&&delete n[O]}}}function k(){R(),a=!0,r!==s&&(r=s,c(r.object))}function R(){s.geometry=null,s.program=null,s.wireframe=!1}return{setup:o,reset:k,resetDefaultState:R,dispose:w,releaseStatesOfGeometry:S,releaseStatesOfObject:E,releaseStatesOfProgram:v,initAttributes:y,enableAttribute:m,disableUnusedAttributes:x}}function by(i,e,t){let n;function s(l){n=l}function r(l,c){i.drawArrays(n,l,c),t.update(c,n,1)}function a(l,c,u){u!==0&&(i.drawArraysInstanced(n,l,c,u),t.update(c,n,u))}function o(l,c,u){if(u===0)return;e.get("WEBGL_multi_draw").multiDrawArraysWEBGL(n,l,0,c,0,u);let d=0;for(let f=0;f<u;f++)d+=c[f];t.update(d,n,1)}this.setMode=s,this.render=r,this.renderInstances=a,this.renderMultiDraw=o}function My(i,e,t,n){let s;function r(){if(s!==void 0)return s;if(e.has("EXT_texture_filter_anisotropic")===!0){let v=e.get("EXT_texture_filter_anisotropic");s=i.getParameter(v.MAX_TEXTURE_MAX_ANISOTROPY_EXT)}else s=0;return s}function a(v){return!(v!==Dn&&n.convert(v)!==i.getParameter(i.IMPLEMENTATION_COLOR_READ_FORMAT))}function o(v){let E=v===Nn&&(e.has("EXT_color_buffer_half_float")||e.has("EXT_color_buffer_float"));return!(v!==un&&v!==bn&&!E&&n.convert(v)!==i.getParameter(i.IMPLEMENTATION_COLOR_READ_TYPE))}function l(v){if(v==="highp"){if(i.getShaderPrecisionFormat(i.VERTEX_SHADER,i.HIGH_FLOAT).precision>0&&i.getShaderPrecisionFormat(i.FRAGMENT_SHADER,i.HIGH_FLOAT).precision>0)return"highp";v="mediump"}return v==="mediump"&&i.getShaderPrecisionFormat(i.VERTEX_SHADER,i.MEDIUM_FLOAT).precision>0&&i.getShaderPrecisionFormat(i.FRAGMENT_SHADER,i.MEDIUM_FLOAT).precision>0?"mediump":"lowp"}let c=t.precision!==void 0?t.precision:"highp",u=l(c);u!==c&&(Ge("WebGLRenderer:",c,"not supported, using",u,"instead."),c=u);let h=t.reversedDepthBuffer===!0&&e.has("EXT_clip_control"),d=t.logarithmicDepthBuffer===!0&&h===!1;t.reversedDepthBuffer===!0&&h===!1&&Ge("WebGLRenderer: Unable to use reversed depth buffer due to missing EXT_clip_control extension. Fallback to default depth buffer."),t.logarithmicDepthBuffer===!0&&h===!0&&Ge("WebGLRenderer: Logarithmic depth buffer is ignored when reversed depth buffer is enabled.");let f=i.getParameter(i.MAX_TEXTURE_IMAGE_UNITS),g=i.getParameter(i.MAX_VERTEX_TEXTURE_IMAGE_UNITS),y=i.getParameter(i.MAX_TEXTURE_SIZE),m=i.getParameter(i.MAX_CUBE_MAP_TEXTURE_SIZE),p=i.getParameter(i.MAX_VERTEX_ATTRIBS),x=i.getParameter(i.MAX_VERTEX_UNIFORM_VECTORS),T=i.getParameter(i.MAX_VARYING_VECTORS),M=i.getParameter(i.MAX_FRAGMENT_UNIFORM_VECTORS),w=i.getParameter(i.MAX_SAMPLES),S=i.getParameter(i.SAMPLES);return{isWebGL2:!0,getMaxAnisotropy:r,getMaxPrecision:l,textureFormatReadable:a,textureTypeReadable:o,precision:c,logarithmicDepthBuffer:d,reversedDepthBuffer:h,maxTextures:f,maxVertexTextures:g,maxTextureSize:y,maxCubemapSize:m,maxAttributes:p,maxVertexUniforms:x,maxVaryings:T,maxFragmentUniforms:M,maxSamples:w,samples:S}}function Sy(i){let e=this,t=null,n=0,s=!1,r=!1,a=new ln,o=new Xe,l={value:null,needsUpdate:!1};this.uniform=l,this.numPlanes=0,this.numIntersection=0,this.init=function(h,d){let f=h.length!==0||d||n!==0||s;return s=d,n=h.length,f},this.beginShadows=function(){r=!0,u(null)},this.endShadows=function(){r=!1},this.setGlobalState=function(h,d){t=u(h,d,0)},this.setState=function(h,d,f){let g=h.clippingPlanes,y=h.clipIntersection,m=h.clipShadows,p=i.get(h);if(!s||g===null||g.length===0||r&&!m)r?u(null):c();else{let x=r?0:n,T=x*4,M=p.clippingState||null;l.value=M,M=u(g,d,T,f);for(let w=0;w!==T;++w)M[w]=t[w];p.clippingState=M,this.numIntersection=y?this.numPlanes:0,this.numPlanes+=x}};function c(){l.value!==t&&(l.value=t,l.needsUpdate=n>0),e.numPlanes=n,e.numIntersection=0}function u(h,d,f,g){let y=h!==null?h.length:0,m=null;if(y!==0){if(m=l.value,g!==!0||m===null){let p=f+y*4,x=d.matrixWorldInverse;o.getNormalMatrix(x),(m===null||m.length<p)&&(m=new Float32Array(p));for(let T=0,M=f;T!==y;++T,M+=4)a.copy(h[T]).applyMatrix4(x,o),a.normal.toArray(m,M),m[M+3]=a.constant}l.value=m,l.needsUpdate=!0}return e.numPlanes=y,e.numIntersection=0,m}}var mf=256,Ey=3,Ty=20,Df=256,Uf=16,wy=3,Ay=new P,Ry=new Ze,Js=class i{constructor(e){this._renderer=e,this._cubeSize=0,this._sourceTarget=null,this._cubeMapGenerator=new Wl(e,"PMREM"),this._blurMaterial=null,this._ggxMaterial=null,this._integrationMaterial=null}fromScene(e,t=0,n=.1,s=100,r={}){let{size:a=256,position:o=Ay}=r,l=this._renderer;this._setSize(a);let c=this._allocateTarget(),u=this._getSourceTarget(!0);t>0&&(u.texture.mipmapsAutoUpdate=!1);let h=l.autoClear,d=l.autoClearColor,f=l.autoClearDepth,g=l.autoClearStencil,y=e.background;l.autoClear=!0,l.autoClearColor=!0,l.autoClearDepth=!0,l.autoClearStencil=!0,y===null&&(e.background=l.getClearColor(Ry));let m=new Ks(n,s,u);return m.position.copy(o),m.update(l,e),l.autoClear=h,l.autoClearColor=d,l.autoClearDepth=f,l.autoClearStencil=g,e.background=y,t>0&&(u.texture.mipmapsAutoUpdate=!0,this._blur(c,t)),this._applyPMREM(c),c}fromEquirectangular(e,t=null){return this._fromTexture(e,t)}fromCubemap(e,t=null){return this._fromTexture(e,t)}compileCubemapShader(){this._cubeMapGenerator.compileCubemapShader()}compileEquirectangularShader(){this._cubeMapGenerator.compileEquirectangularShader()}dispose(){this._sourceTarget!==null&&this._sourceTarget.dispose(),this._blurMaterial!==null&&this._blurMaterial.dispose(),this._ggxMaterial!==null&&this._ggxMaterial.dispose(),this._integrationMaterial!==null&&this._integrationMaterial.dispose(),this._cubeMapGenerator.dispose()}static lodToRoughness(e,t){return t>0?1-Math.sqrt(1-e/t):0}_setSize(e){this._cubeSize=Math.max(mf,zl(e))}_fromTexture(e,t){e.mapping===pi||e.mapping===Di?this._setSize(e.image.length===0?mf:e.image[0].width||e.image[0].image.width):this._setSize(e.image.width/4);let n=t||this._allocateTarget();return this._cubeMapGenerator.fromTexture(e,this._getSourceTarget()),this._applyPMREM(n),n}_allocateTarget(){let e=this._cubeSize,t=Xl(e,!1,!1),n=Math.log2(e)-Ey;for(let s=0;s<=n;s++)t.texture.mipmaps.push({width:e>>s,height:e>>s});return t.texture.name="PMREM",t.texture.isPMREMTexture=!0,t}_getSourceTarget(e=!1){let t=this._cubeSize,n=this._sourceTarget;return(n===null||n.width!==t||e&&n.depthBuffer===!1)&&(n!==null&&n.dispose(),this._sourceTarget=Xl(t,!0,e)),this._sourceTarget}_applyPMREM(e){this._ggxMaterial===null&&(this._ggxMaterial=Cy(),this._integrationMaterial=Py());let t=this._cubeSize,n=e.texture.mipmaps.length-1,s=this._ggxMaterial.uniforms;s.envMap.value=this._sourceTarget.texture;let r=this._integrationMaterial.uniforms;r.envMap.value=this._sourceTarget.texture,r.sourceLod.value=Math.log2(t/Uf);for(let a=0;a<=n;a++){let o=i.lodToRoughness(a,n);if(a>n-wy)r.roughness.value=o,this._cubeMapGenerator.render(e,a,this._integrationMaterial);else{let l=o>0?Math.log2(t)+.5*Math.log2(6/(Df*Math.pow(o,4)))+.5:0;s.roughness.value=o,s.lodBias.value=l,this._cubeMapGenerator.render(e,a,this._ggxMaterial)}}}_blur(e,t){this._blurMaterial===null&&(this._blurMaterial=Iy());let n=this._blurMaterial,s=n.uniforms,r=this._sourceTarget;s.sigma.value=Math.min(t,Math.PI)/Math.SQRT2,s.envMap.value=r.texture,this._cubeMapGenerator.render(e,0,n),s.envMap.value=e.texture,this._cubeMapGenerator.render(r,0,n)}};function Cy(){return Qs("PMREMGGXConvolution",{envMap:{value:null},roughness:{value:0},lodBias:{value:0}},`

		#define GGX_SAMPLES ${Df}u

		varying vec3 vWorldDirection;

		uniform samplerCube envMap;
		uniform float roughness;
		uniform float lodBias;

		#include <common>

		// Van der Corput radical inverse
		float radicalInverse_VdC( uint bits ) {

			bits = ( bits << 16u ) | ( bits >> 16u );
			bits = ( ( bits & 0x55555555u ) << 1u ) | ( ( bits & 0xAAAAAAAAu ) >> 1u );
			bits = ( ( bits & 0x33333333u ) << 2u ) | ( ( bits & 0xCCCCCCCCu ) >> 2u );
			bits = ( ( bits & 0x0F0F0F0Fu ) << 4u ) | ( ( bits & 0xF0F0F0F0u ) >> 4u );
			bits = ( ( bits & 0x00FF00FFu ) << 8u ) | ( ( bits & 0xFF00FF00u ) >> 8u );
			return float( bits ) * 2.3283064365386963e-10; // / 0x100000000

		}

		// Hammersley sequence
		vec2 hammersley( uint i, uint N ) {

			return vec2( float( i ) / float( N ), radicalInverse_VdC( i ) );

		}

		void main() {

			vec3 N = normalize( vWorldDirection );

			// For very low roughness, just sample the environment directly
			if ( roughness < 0.001 ) {

				gl_FragColor = vec4( textureLod( envMap, N, 0.0 ).rgb, 1.0 );
				return;

			}

			float alpha = roughness * roughness;
			float alpha2 = alpha * alpha;

			// Tangent space basis for VNDF sampling
			vec3 up = abs( N.z ) < 0.999 ? vec3( 0.0, 0.0, 1.0 ) : vec3( 1.0, 0.0, 0.0 );
			vec3 tangent = normalize( cross( up, N ) );
			vec3 bitangent = cross( N, tangent );

			vec3 prefilteredColor = vec3( 0.0 );
			float totalWeight = 0.0;

			for ( uint i = 0u; i < GGX_SAMPLES; i ++ ) {

				vec2 Xi = hammersley( i, GGX_SAMPLES );

				// With V = N, sample the reflected direction directly.
				float invQ = 1.0 / ( 1.0 - Xi.x + alpha2 * Xi.x );
				float NdotL = ( 1.0 - Xi.x - alpha2 * Xi.x ) * invQ;

				if ( NdotL > 0.0 ) {

					float phi = 2.0 * PI * Xi.y;
					float sinTheta = 2.0 * alpha * sqrt( Xi.x * ( 1.0 - Xi.x ) ) * invQ;
					vec3 L = N * NdotL + ( tangent * cos( phi ) + bitangent * sin( phi ) ) * sinTheta;

					// Match the source mip to the sample's solid angle. The terms
					// independent of the sample are precomputed in lodBias.
					float d = alpha2 * invQ;
					float lod = max( log2( d ) + lodBias, 0.0 );

					// Weight by NdotL for the split-sum approximation
					prefilteredColor += textureLod( envMap, L, lod ).rgb * NdotL;
					totalWeight += NdotL;

				}

			}

			gl_FragColor = vec4( prefilteredColor / totalWeight, 1.0 );

		}
	`)}function Py(){return Qs("PMREMGGXIntegration",{envMap:{value:null},roughness:{value:0},sourceLod:{value:0},sourceSize:{value:Uf}},`

		varying vec3 vWorldDirection;

		uniform samplerCube envMap;
		uniform float roughness;
		uniform float sourceLod;
		uniform int sourceSize;

		void main() {

			vec3 N = normalize( vWorldDirection );

			float alpha = roughness * roughness;
			float alpha2 = alpha * alpha;

			float texelSize = 2.0 / float( sourceSize );

			vec3 prefilteredColor = vec3( 0.0 );
			float totalWeight = 0.0;

			// Pair opposite texels: only the one in N's hemisphere contributes.
			for ( int face = 0; face < 3; face ++ ) {

				for ( int y = 0; y < sourceSize; y ++ ) {

					for ( int x = 0; x < sourceSize; x ++ ) {

						vec2 uv = ( vec2( x, y ) + 0.5 ) * texelSize - 1.0;
						vec3 texelDirection = face == 0 ? vec3( 1.0, uv ) : ( face == 1 ? vec3( uv.x, 1.0, uv.y ) : vec3( uv, 1.0 ) );

						float invDistance = inversesqrt( 1.0 + dot( uv, uv ) );
						float NdotL = dot( N, texelDirection );
						texelDirection *= NdotL < 0.0 ? - 1.0 : 1.0;
						NdotL = abs( NdotL ) * invDistance;

						// With V = N, NdotH squared is ( 1 + NdotL ) / 2. Common factors
						// in the GGX distribution and texel solid angle cancel when normalized.
						float d = 1.0 + alpha2 + ( alpha2 - 1.0 ) * NdotL;
						float weight = NdotL * invDistance * invDistance * invDistance / ( d * d );

						prefilteredColor += textureLod( envMap, texelDirection, sourceLod ).rgb * weight;
						totalWeight += weight;

					}

				}

			}

			gl_FragColor = vec4( prefilteredColor / totalWeight, 1.0 );

		}
	`)}function Iy(){return Qs("PMREMSphericalGaussianBlur",{envMap:{value:null},sigma:{value:0}},`

		#define SAMPLES ${Ty}
		#define GOLDEN_ANGLE 2.39996322973

		varying vec3 vWorldDirection;

		uniform samplerCube envMap;
		uniform float sigma;

		#include <common>

		void main() {

			vec3 outputDirection = normalize( vWorldDirection );

			vec3 up = abs( outputDirection.z ) < 0.999 ? vec3( 0.0, 0.0, 1.0 ) : vec3( 1.0, 0.0, 0.0 );
			vec3 tangent = normalize( cross( up, outputDirection ) );
			vec3 bitangent = cross( outputDirection, tangent );

			// Truncate the kernel at three standard deviations or at the antipode.
			float thetaMax = min( 3.0 * sigma, PI );
			float truncation = 1.0 - exp( - 0.5 * thetaMax * thetaMax / ( sigma * sigma ) );

			vec3 accumColor = vec3( 0.0 );
			float accumWeight = 0.0;

			for ( int i = 0; i < SAMPLES; i ++ ) {

				// Stratified inverse-CDF sampling of the Gaussian, placed on a golden-angle spiral.
				float stratum = ( float( i ) + 0.5 ) / float( SAMPLES );
				float theta = sigma * sqrt( - 2.0 * log( 1.0 - stratum * truncation ) );
				float phi = float( i ) * GOLDEN_ANGLE;

				vec3 offset = cos( phi ) * tangent + sin( phi ) * bitangent;
				vec3 sampleDirection = cos( theta ) * outputDirection + sin( theta ) * offset;

				// Correct the planar sample density to solid angle.
				float weight = sin( theta ) / theta;

				accumColor += weight * textureLod( envMap, sampleDirection, 0.0 ).rgb;
				accumWeight += weight;

			}

			gl_FragColor = vec4( accumColor / accumWeight, 1.0 );

		}
	`)}function ky(i){let e=new WeakMap,t=new WeakMap,n=null;function s(d,f=!1){return d==null?null:f?a(d):r(d)}function r(d){if(d&&d.isTexture){let f=d.mapping;if(f===as||f===aa)if(e.has(d)){let g=e.get(d).texture;return o(g,d.mapping)}else{let g=d.image;if(g&&g.height>0){let y=new ga(g.height);return y.fromEquirectangularTexture(i,d),e.set(d,y),d.addEventListener("dispose",c),o(y.texture,d.mapping)}else return null}}return d}function a(d){if(d&&d.isTexture&&d.isPMREMTexture!==!0){let f=d.mapping,g=f===as||f===aa,y=f===pi||f===Di;if(g||y){let m=t.get(d),p=m!==void 0?m.texture.pmremVersion:0;if(d.isRenderTargetTexture&&d.pmremVersion!==p)return n===null&&(n=new Js(i)),m=g?n.fromEquirectangular(d,m):n.fromCubemap(d,m),m.texture.pmremVersion=d.pmremVersion,t.set(d,m),m.texture;if(m!==void 0)return m.texture;{let x=d.image;return g&&x&&x.height>0||y&&x&&l(x)?(n===null&&(n=new Js(i)),m=g?n.fromEquirectangular(d):n.fromCubemap(d),m.texture.pmremVersion=d.pmremVersion,t.set(d,m),d.addEventListener("dispose",u),m.texture):null}}}return d}function o(d,f){return f===as?d.mapping=pi:f===aa&&(d.mapping=Di),d}function l(d){let f=0,g=6;for(let y=0;y<g;y++)d[y]!==void 0&&f++;return f===g}function c(d){let f=d.target;f.removeEventListener("dispose",c);let g=e.get(f);g!==void 0&&(e.delete(f),g.dispose())}function u(d){let f=d.target;f.removeEventListener("dispose",u);let g=t.get(f);g!==void 0&&(t.delete(f),g.dispose())}function h(){e=new WeakMap,t=new WeakMap,n!==null&&(n.dispose(),n=null)}return{get:s,dispose:h}}function Ly(i){let e={};function t(n){if(e[n]!==void 0)return e[n];let s=i.getExtension(n);return e[n]=s,s}return{has:function(n){return t(n)!==null},init:function(){t("EXT_color_buffer_float"),t("WEBGL_clip_cull_distance"),t("OES_texture_float_linear"),t("EXT_color_buffer_half_float"),t("WEBGL_multisampled_render_to_texture"),t("WEBGL_render_shared_exponent")},get:function(n){let s=t(n);return s===null&&Gn("WebGLRenderer: "+n+" extension not supported."),s}}}function Ny(i,e,t,n){let s={},r=new WeakMap,a=new FinalizationRegistry(g=>delete s[g]);function o(g){l(g.target)}function l(g){g.index!==null&&e.remove(g.index);for(let m in g.attributes)e.remove(g.attributes[m]);g.removeEventListener("dispose",o),delete s[g.id],a.unregister(g);let y=r.get(g);y&&(e.remove(y),r.delete(g)),n.releaseStatesOfGeometry(g),g.isInstancedBufferGeometry===!0&&delete g._maxInstanceCount,t.memory.geometries--}function c(g,y){return s[y.id]!==void 0||(y.addEventListener("dispose",o),s[y.id]=new WeakRef(y),a.register(y,y.id,y),t.memory.geometries++),y}function u(g){let y=g.attributes;for(let m in y)e.update(y[m],i.ARRAY_BUFFER)}function h(g){let y=g.index,m=g.attributes.position,p=0;if(m===void 0)return;let x=y!==null?y.count:m.count-1,T=m.count>=65535?Dr:Nr,M=new T(Math.ceil(x/3)*6,1),w=M.array;if(y!==null){let v=y.array;p=y.version;for(let E=0,k=0;E<x;E+=3){let R=v[E+0],D=v[E+1],O=v[E+2];w[k++]=R,w[k++]=D,w[k++]=D,w[k++]=O,w[k++]=O,w[k++]=R}}else{p=m.version;for(let v=0,E=0;v<x;v+=3){let k=v+0,R=v+1,D=v+2;w[E++]=k,w[E++]=R,w[E++]=R,w[E++]=D,w[E++]=D,w[E++]=k}}M.version=p;let S=r.get(g);S&&e.remove(S),r.set(g,M)}function d(g){let y=r.get(g);if(y){let m=g.index;m!==null&&y.version<m.version&&h(g)}else h(g);return r.get(g)}function f(){for(let g in s){let y=s[g].deref();y!==void 0&&l(y)}}return{get:c,update:u,getWireframeAttribute:d,dispose:f}}function Dy(i,e,t){let n;function s(h){n=h}let r,a;function o(h){r=h.type,a=h.bytesPerElement}function l(h,d){i.drawElements(n,d,r,h*a),t.update(d,n,1)}function c(h,d,f){f!==0&&(i.drawElementsInstanced(n,d,r,h*a,f),t.update(d,n,f))}function u(h,d,f){if(f===0)return;e.get("WEBGL_multi_draw").multiDrawElementsWEBGL(n,d,0,r,h,0,f);let y=0;for(let m=0;m<f;m++)y+=d[m];t.update(y,n,1)}this.setMode=s,this.setIndex=o,this.render=l,this.renderInstances=c,this.renderMultiDraw=u}function Uy(i){let e={geometries:0,textures:0},t={frame:0,calls:0,triangles:0,points:0,lines:0};function n(r,a,o){switch(t.calls++,a){case i.TRIANGLES:t.triangles+=o*(r/3);break;case i.LINES:t.lines+=o*(r/2);break;case i.LINE_STRIP:t.lines+=o*(r-1);break;case i.LINE_LOOP:t.lines+=o*r;break;case i.POINTS:t.points+=o*r;break;default:Fe("WebGLInfo: Unknown draw mode:",a);break}}function s(){t.calls=0,t.triangles=0,t.points=0,t.lines=0}return{memory:e,render:t,programs:null,autoReset:!0,reset:s,update:n}}function Oy(i,e,t){let n=new WeakMap,s=new xt;function r(a,o,l){let c=a.morphTargetInfluences,u=o.morphAttributes.position||o.morphAttributes.normal||o.morphAttributes.color,h=u!==void 0?u.length:0,d=n.get(o);if(d===void 0||d.count!==h){let k=function(){v.dispose(),n.delete(o),o.removeEventListener("dispose",k)};d!==void 0&&d.texture.dispose();let f=o.morphAttributes.position!==void 0,g=o.morphAttributes.normal!==void 0,y=o.morphAttributes.color!==void 0,m=o.morphAttributes.position||[],p=o.morphAttributes.normal||[],x=o.morphAttributes.color||[],T=0;f===!0&&(T=1),g===!0&&(T=2),y===!0&&(T=3);let M=o.attributes.position.count*T,w=1;M>e.maxTextureSize&&(w=Math.ceil(M/e.maxTextureSize),M=e.maxTextureSize);let S=new Float32Array(M*w*4*h),v=new Lr(S,M,w,h);v.type=bn,v.needsUpdate=!0;let E=T*4;for(let R=0;R<h;R++){let D=m[R],O=p[R],I=x[R],U=M*w*4*R;for(let F=0;F<D.count;F++){let X=F*E;f===!0&&(s.fromBufferAttribute(D,F),S[U+X+0]=s.x,S[U+X+1]=s.y,S[U+X+2]=s.z,S[U+X+3]=0),g===!0&&(s.fromBufferAttribute(O,F),S[U+X+4]=s.x,S[U+X+5]=s.y,S[U+X+6]=s.z,S[U+X+7]=0),y===!0&&(s.fromBufferAttribute(I,F),S[U+X+8]=s.x,S[U+X+9]=s.y,S[U+X+10]=s.z,S[U+X+11]=I.itemSize===4?s.w:1)}}d={count:h,texture:v,size:new ne(M,w)},n.set(o,d),o.addEventListener("dispose",k)}if(a.isInstancedMesh===!0&&a.morphTexture!==null)l.getUniforms().setValue(i,"morphTexture",a.morphTexture,t);else{let f=0;for(let y=0;y<c.length;y++)f+=c[y];let g=o.morphTargetsRelative?1:1-f;l.getUniforms().setValue(i,"morphTargetBaseInfluence",g),l.getUniforms().setValue(i,"morphTargetInfluences",c)}l.getUniforms().setValue(i,"morphTargetsTexture",d.texture,t),l.getUniforms().setValue(i,"morphTargetsTextureSize",d.size)}return{update:r}}function Fy(i,e,t,n,s){let r=new WeakMap;function a(c){let u=s.render.frame,h=c.geometry,d=e.get(c,h);if(r.get(d)!==u&&(e.update(d),r.set(d,u)),c.isInstancedMesh&&(c.hasEventListener("dispose",l)===!1&&c.addEventListener("dispose",l),r.get(c)!==u&&(t.update(c.instanceMatrix,i.ARRAY_BUFFER),c.instanceColor!==null&&t.update(c.instanceColor,i.ARRAY_BUFFER),r.set(c,u))),c.isSkinnedMesh){let f=c.skeleton;r.get(f)!==u&&(f.update(),r.set(f,u))}return d}function o(){r=new WeakMap}function l(c){let u=c.target;u.removeEventListener("dispose",l),n.releaseStatesOfObject(u),t.remove(u.instanceMatrix),u.instanceColor!==null&&t.remove(u.instanceColor)}return{update:a,dispose:o}}var By={[cu]:"LINEAR_TONE_MAPPING",[uu]:"REINHARD_TONE_MAPPING",[hu]:"CINEON_TONE_MAPPING",[du]:"ACES_FILMIC_TONE_MAPPING",[pu]:"AGX_TONE_MAPPING",[mu]:"NEUTRAL_TONE_MAPPING",[fu]:"CUSTOM_TONE_MAPPING"};function zy(i,e,t,n,s,r){let a=new pn(e,t,{type:i,depthBuffer:s,stencilBuffer:r,samples:n?4:0,storeMultisampledDepthBuffer:!1,storeMultisampledStencilBuffer:!1,resolveDepthBuffer:!1,resolveStencilBuffer:!1}),o=null,l=null,c=null,u=new Nt;u.setAttribute("position",new et([-1,3,0,-1,-1,0,3,-1,0],3)),u.setAttribute("uv",new et([0,2,0,0,2,0],2));let h=new Ho({uniforms:{tDiffuse:{value:null}},vertexShader:`
			precision highp float;

			uniform mat4 modelViewMatrix;
			uniform mat4 projectionMatrix;

			attribute vec3 position;
			attribute vec2 uv;

			varying vec2 vUv;

			void main() {
				vUv = uv;
				gl_Position = projectionMatrix * modelViewMatrix * vec4( position, 1.0 );
			}`,fragmentShader:`
			precision highp float;

			uniform sampler2D tDiffuse;

			varying vec2 vUv;

			#include <tonemapping_pars_fragment>
			#include <colorspace_pars_fragment>

			void main() {
				gl_FragColor = texture2D( tDiffuse, vUv );

				#ifdef LINEAR_TONE_MAPPING
					gl_FragColor.rgb = LinearToneMapping( gl_FragColor.rgb );
				#elif defined( REINHARD_TONE_MAPPING )
					gl_FragColor.rgb = ReinhardToneMapping( gl_FragColor.rgb );
				#elif defined( CINEON_TONE_MAPPING )
					gl_FragColor.rgb = CineonToneMapping( gl_FragColor.rgb );
				#elif defined( ACES_FILMIC_TONE_MAPPING )
					gl_FragColor.rgb = ACESFilmicToneMapping( gl_FragColor.rgb );
				#elif defined( AGX_TONE_MAPPING )
					gl_FragColor.rgb = AgXToneMapping( gl_FragColor.rgb );
				#elif defined( NEUTRAL_TONE_MAPPING )
					gl_FragColor.rgb = NeutralToneMapping( gl_FragColor.rgb );
				#elif defined( CUSTOM_TONE_MAPPING )
					gl_FragColor.rgb = CustomToneMapping( gl_FragColor.rgb );
				#endif

				#ifdef SRGB_TRANSFER
					gl_FragColor = sRGBTransferOETF( gl_FragColor );
				#endif
			}`,depthTest:!1,depthWrite:!1}),d=new ft(u,h),f=new sa(-1,1,1,-1,0,1),g=null,y=null,m=!1,p,x=null,T=[],M=!1,w=performance.now();this.setSize=function(S,v){a.setSize(S,v),o!==null&&o.setSize(S,v),l!==null&&l.setSize(S,v);for(let E=0;E<T.length;E++){let k=T[E];k.setSize&&k.setSize(S,v)}},this.setEffects=function(S){T=S,M=T.length>0&&T[0].isRenderPass===!0;let v=a.width,E=a.height;T.length>0&&o===null&&(o=new pn(v,E,{type:Nn,depthBuffer:!1,stencilBuffer:!1}),l=new pn(v,E,{type:Nn,depthBuffer:!1,stencilBuffer:!1}));let k=s===!0&&T.some(R=>R.needsDepthTexture===!0);k!==(a.depthTexture!==null)&&(k===!0&&c===null&&(c=new hi(v,E),r===!0&&(c.format=Jn,c.type=ls)),a.dispose(),a.depthTexture=k?c:null,a.resolveDepthBuffer=k,a.storeMultisampledDepthBuffer=k);for(let R=0;R<T.length;R++){let D=T[R];D.setSize&&D.setSize(v,E),k&&D.needsDepthTexture===!0&&D.setDepthTexture&&D.setDepthTexture(c)}},this.begin=function(S,v){if(m||S.toneMapping===Zn&&T.length===0)return!1;if(x=v,v!==null){let E=v.width,k=v.height;(a.width!==E||a.height!==k)&&this.setSize(E,k)}return M===!1&&S.setRenderTarget(a),p=S.toneMapping,S.toneMapping=Zn,!0},this.hasRenderPass=function(){return M},this.end=function(S){S.toneMapping=p,m=!0;let v=performance.now(),E=(v-w)/1e3;w=v;let k=a,R=o;for(let D=0;D<T.length;D++){let O=T[D];O.enabled!==!1&&(O.render(S,R,k,E),O.needsSwap!==!1&&(k=R,R=R===o?l:o))}if(g!==S.outputColorSpace||y!==S.toneMapping){g=S.outputColorSpace,y=S.toneMapping,h.defines={},at.getTransfer(g)===ht&&(h.defines.SRGB_TRANSFER="");let D=By[y];D&&(h.defines[D]=""),h.needsUpdate=!0}h.uniforms.tDiffuse.value=k.texture,S.setRenderTarget(x),S.render(d,f),x=null,m=!1},this.isCompositing=function(){return m},this.dispose=function(){a.dispose(),o!==null&&o.dispose(),l!==null&&l.dispose(),c!==null&&c.dispose(),u.dispose(),h.dispose()}}var Of=new tn,Ff=new hi(1,1),Bf=new zr(1),zf=new Lr,Hf=new Io,Gf=new Br,gf=[],yf=[],vf=new Float32Array(16),xf=new Float32Array(9),_f=new Float32Array(4);function er(i,e,t){let n=i[0];if(n<=0||n>0)return i;let s=e*t,r=gf[s];if(r===void 0&&(r=new Float32Array(s),gf[s]=r),e!==0){n.toArray(r,0);for(let a=1,o=0;a!==e;++a)o+=t,i[a].toArray(r,o)}return r}function Bt(i,e){if(i.length!==e.length)return!1;for(let t=0,n=i.length;t<n;t++)if(i[t]!==e[t])return!1;return!0}function zt(i,e){for(let t=0,n=e.length;t<n;t++)i[t]=e[t]}function Kl(i,e){let t=yf[e];t===void 0&&(t=new Int32Array(e),yf[e]=t);for(let n=0;n!==e;++n)t[n]=i.allocateTextureUnit();return t}function Hy(i,e){let t=this.cache;t[0]!==e&&(i.uniform1f(this.addr,e),t[0]=e)}function Gy(i,e){let t=this.cache;if(e.x!==void 0)(t[0]!==e.x||t[1]!==e.y)&&(i.uniform2f(this.addr,e.x,e.y),t[0]=e.x,t[1]=e.y);else{if(Bt(t,e))return;i.uniform2fv(this.addr,e),zt(t,e)}}function Vy(i,e){let t=this.cache;if(e.x!==void 0)(t[0]!==e.x||t[1]!==e.y||t[2]!==e.z)&&(i.uniform3f(this.addr,e.x,e.y,e.z),t[0]=e.x,t[1]=e.y,t[2]=e.z);else if(e.r!==void 0)(t[0]!==e.r||t[1]!==e.g||t[2]!==e.b)&&(i.uniform3f(this.addr,e.r,e.g,e.b),t[0]=e.r,t[1]=e.g,t[2]=e.b);else{if(Bt(t,e))return;i.uniform3fv(this.addr,e),zt(t,e)}}function Wy(i,e){let t=this.cache;if(e.x!==void 0)(t[0]!==e.x||t[1]!==e.y||t[2]!==e.z||t[3]!==e.w)&&(i.uniform4f(this.addr,e.x,e.y,e.z,e.w),t[0]=e.x,t[1]=e.y,t[2]=e.z,t[3]=e.w);else{if(Bt(t,e))return;i.uniform4fv(this.addr,e),zt(t,e)}}function Xy(i,e){let t=this.cache,n=e.elements;if(n===void 0){if(Bt(t,e))return;i.uniformMatrix2fv(this.addr,!1,e),zt(t,e)}else{if(Bt(t,n))return;_f.set(n),i.uniformMatrix2fv(this.addr,!1,_f),zt(t,n)}}function Ky(i,e){let t=this.cache,n=e.elements;if(n===void 0){if(Bt(t,e))return;i.uniformMatrix3fv(this.addr,!1,e),zt(t,e)}else{if(Bt(t,n))return;xf.set(n),i.uniformMatrix3fv(this.addr,!1,xf),zt(t,n)}}function qy(i,e){let t=this.cache,n=e.elements;if(n===void 0){if(Bt(t,e))return;i.uniformMatrix4fv(this.addr,!1,e),zt(t,e)}else{if(Bt(t,n))return;vf.set(n),i.uniformMatrix4fv(this.addr,!1,vf),zt(t,n)}}function Yy(i,e){let t=this.cache;e=Number(e),t[0]!==e&&(i.uniform1i(this.addr,e),t[0]=e)}function $y(i,e){let t=this.cache;if(e.x!==void 0)(t[0]!==e.x||t[1]!==e.y)&&(i.uniform2i(this.addr,e.x,e.y),t[0]=e.x,t[1]=e.y);else{if(Bt(t,e))return;i.uniform2iv(this.addr,e),zt(t,e)}}function Zy(i,e){let t=this.cache;if(e.x!==void 0)(t[0]!==e.x||t[1]!==e.y||t[2]!==e.z)&&(i.uniform3i(this.addr,e.x,e.y,e.z),t[0]=e.x,t[1]=e.y,t[2]=e.z);else{if(Bt(t,e))return;i.uniform3iv(this.addr,e),zt(t,e)}}function Jy(i,e){let t=this.cache;if(e.x!==void 0)(t[0]!==e.x||t[1]!==e.y||t[2]!==e.z||t[3]!==e.w)&&(i.uniform4i(this.addr,e.x,e.y,e.z,e.w),t[0]=e.x,t[1]=e.y,t[2]=e.z,t[3]=e.w);else{if(Bt(t,e))return;i.uniform4iv(this.addr,e),zt(t,e)}}function jy(i,e){let t=this.cache;t[0]!==e&&(i.uniform1ui(this.addr,e),t[0]=e)}function Qy(i,e){let t=this.cache;if(e.x!==void 0)(t[0]!==e.x||t[1]!==e.y)&&(i.uniform2ui(this.addr,e.x,e.y),t[0]=e.x,t[1]=e.y);else{if(Bt(t,e))return;i.uniform2uiv(this.addr,e),zt(t,e)}}function ev(i,e){let t=this.cache;if(e.x!==void 0)(t[0]!==e.x||t[1]!==e.y||t[2]!==e.z)&&(i.uniform3ui(this.addr,e.x,e.y,e.z),t[0]=e.x,t[1]=e.y,t[2]=e.z);else{if(Bt(t,e))return;i.uniform3uiv(this.addr,e),zt(t,e)}}function tv(i,e){let t=this.cache;if(e.x!==void 0)(t[0]!==e.x||t[1]!==e.y||t[2]!==e.z||t[3]!==e.w)&&(i.uniform4ui(this.addr,e.x,e.y,e.z,e.w),t[0]=e.x,t[1]=e.y,t[2]=e.z,t[3]=e.w);else{if(Bt(t,e))return;i.uniform4uiv(this.addr,e),zt(t,e)}}function ql(i){return i.version===0&&(i.compareFunction=Au,i.needsUpdate=!0),i}function nv(i,e,t){let n=this.cache,s=t.allocateTextureUnit();n[0]!==s&&(i.uniform1i(this.addr,s),n[0]=s);let r;this.type===i.SAMPLER_2D_SHADOW?r=ql(Ff):r=Of,t.setTexture2D(e||r,s)}function iv(i,e,t){let n=this.cache,s=t.allocateTextureUnit();n[0]!==s&&(i.uniform1i(this.addr,s),n[0]=s),t.setTexture3D(e||Hf,s)}function sv(i,e,t){let n=this.cache,s=t.allocateTextureUnit();n[0]!==s&&(i.uniform1i(this.addr,s),n[0]=s);let r;this.type===i.SAMPLER_CUBE_SHADOW?r=ql(Bf):r=Gf,t.setTextureCube(e||r,s)}function rv(i,e,t){let n=this.cache,s=t.allocateTextureUnit();n[0]!==s&&(i.uniform1i(this.addr,s),n[0]=s),t.setTexture2DArray(e||zf,s)}function av(i){switch(i){case 5126:return Hy;case 35664:return Gy;case 35665:return Vy;case 35666:return Wy;case 35674:return Xy;case 35675:return Ky;case 35676:return qy;case 5124:case 35670:return Yy;case 35667:case 35671:return $y;case 35668:case 35672:return Zy;case 35669:case 35673:return Jy;case 5125:return jy;case 36294:return Qy;case 36295:return ev;case 36296:return tv;case 35678:case 36198:case 36298:case 36306:case 35682:return nv;case 35679:case 36299:case 36307:return iv;case 35680:case 36300:case 36308:case 36293:return sv;case 36289:case 36303:case 36311:case 36292:return rv}}function ov(i,e){i.uniform1fv(this.addr,e)}function lv(i,e){let t=er(e,this.size,2);i.uniform2fv(this.addr,t)}function cv(i,e){let t=er(e,this.size,3);i.uniform3fv(this.addr,t)}function uv(i,e){let t=er(e,this.size,4);i.uniform4fv(this.addr,t)}function hv(i,e){let t=er(e,this.size,4);i.uniformMatrix2fv(this.addr,!1,t)}function dv(i,e){let t=er(e,this.size,9);i.uniformMatrix3fv(this.addr,!1,t)}function fv(i,e){let t=er(e,this.size,16);i.uniformMatrix4fv(this.addr,!1,t)}function pv(i,e){i.uniform1iv(this.addr,e)}function mv(i,e){i.uniform2iv(this.addr,e)}function gv(i,e){i.uniform3iv(this.addr,e)}function yv(i,e){i.uniform4iv(this.addr,e)}function vv(i,e){i.uniform1uiv(this.addr,e)}function xv(i,e){i.uniform2uiv(this.addr,e)}function _v(i,e){i.uniform3uiv(this.addr,e)}function bv(i,e){i.uniform4uiv(this.addr,e)}function Mv(i,e,t){let n=this.cache,s=e.length,r=Kl(t,s);Bt(n,r)||(i.uniform1iv(this.addr,r),zt(n,r));let a;this.type===i.SAMPLER_2D_SHADOW?a=ql(Ff):a=Of;for(let o=0;o!==s;++o)t.setTexture2D(e[o]||a,r[o])}function Sv(i,e,t){let n=this.cache,s=e.length,r=Kl(t,s);Bt(n,r)||(i.uniform1iv(this.addr,r),zt(n,r));for(let a=0;a!==s;++a)t.setTexture3D(e[a]||Hf,r[a])}function Ev(i,e,t){let n=this.cache,s=e.length,r=Kl(t,s);Bt(n,r)||(i.uniform1iv(this.addr,r),zt(n,r));let a;this.type===i.SAMPLER_CUBE_SHADOW?a=ql(Bf):a=Gf;for(let o=0;o!==s;++o)t.setTextureCube(e[o]||a,r[o])}function Tv(i,e,t){let n=this.cache,s=e.length,r=Kl(t,s);Bt(n,r)||(i.uniform1iv(this.addr,r),zt(n,r));for(let a=0;a!==s;++a)t.setTexture2DArray(e[a]||zf,r[a])}function wv(i){switch(i){case 5126:return ov;case 35664:return lv;case 35665:return cv;case 35666:return uv;case 35674:return hv;case 35675:return dv;case 35676:return fv;case 5124:case 35670:return pv;case 35667:case 35671:return mv;case 35668:case 35672:return gv;case 35669:case 35673:return yv;case 5125:return vv;case 36294:return xv;case 36295:return _v;case 36296:return bv;case 35678:case 36198:case 36298:case 36306:case 35682:return Mv;case 35679:case 36299:case 36307:return Sv;case 35680:case 36300:case 36308:case 36293:return Ev;case 36289:case 36303:case 36311:case 36292:return Tv}}var Vu=class{constructor(e,t,n){this.id=e,this.addr=n,this.cache=[],this.type=t.type,this.setValue=av(t.type)}},Wu=class{constructor(e,t,n){this.id=e,this.addr=n,this.cache=[],this.type=t.type,this.size=t.size,this.setValue=wv(t.type)}},Xu=class{constructor(e){this.id=e,this.seq=[],this.map={}}setValue(e,t,n){let s=this.seq;for(let r=0,a=s.length;r!==a;++r){let o=s[r];o.setValue(e,t[o.id],n)}}},zu=/(\w+)(\])?(\[|\.)?/g;function bf(i,e){i.seq.push(e),i.map[e.id]=e}function Av(i,e,t){let n=i.name,s=n.length;for(zu.lastIndex=0;;){let r=zu.exec(n),a=zu.lastIndex,o=r[1],l=r[2]==="]",c=r[3];if(l&&(o=o|0),c===void 0||c==="["&&a+2===s){bf(t,c===void 0?new Vu(o,i,e):new Wu(o,i,e));break}else{let h=t.map[o];h===void 0&&(h=new Xu(o),bf(t,h)),t=h}}}var Zs=class{constructor(e,t){this.seq=[],this.map={};let n=e.getProgramParameter(t,e.ACTIVE_UNIFORMS);for(let a=0;a<n;++a){let o=e.getActiveUniform(t,a),l=e.getUniformLocation(t,o.name);Av(o,l,this)}let s=[],r=[];for(let a of this.seq)a.type===e.SAMPLER_2D_SHADOW||a.type===e.SAMPLER_CUBE_SHADOW||a.type===e.SAMPLER_2D_ARRAY_SHADOW?s.push(a):r.push(a);s.length>0&&(this.seq=s.concat(r))}setValue(e,t,n,s){let r=this.map[t];r!==void 0&&r.setValue(e,n,s)}setOptional(e,t,n){let s=t[n];s!==void 0&&this.setValue(e,n,s)}static upload(e,t,n,s){for(let r=0,a=t.length;r!==a;++r){let o=t[r],l=n[o.id];l.needsUpdate!==!1&&o.setValue(e,l.value,s)}}static seqWithValue(e,t){let n=[];for(let s=0,r=e.length;s!==r;++s){let a=e[s];a.id in t&&n.push(a)}return n}};function Mf(i,e,t){let n=i.createShader(e);return i.shaderSource(n,t),i.compileShader(n),n}var Rv=37297,Cv=0;function Pv(i,e){let t=i.split(`
`),n=[],s=Math.max(e-6,0),r=Math.min(e+6,t.length);for(let a=s;a<r;a++){let o=a+1;n.push(`${o===e?">":" "} ${o}: ${t[a]}`)}return n.join(`
`)}var Sf=new Xe;function Iv(i){at._getMatrix(Sf,at.workingColorSpace,i);let e=`mat3( ${Sf.elements.map(t=>t.toFixed(4))} )`;switch(at.getTransfer(i)){case Cr:return[e,"LinearTransferOETF"];case ht:return[e,"sRGBTransferOETF"];default:return Ge("WebGLProgram: Unsupported color space: ",i),[e,"LinearTransferOETF"]}}function Ef(i,e,t){let n=i.getShaderParameter(e,i.COMPILE_STATUS),r=(i.getShaderInfoLog(e)||"").trim();if(n&&r==="")return"";let a=/ERROR: 0:(\d+)/.exec(r);if(a){let o=parseInt(a[1]);return t.toUpperCase()+`

`+r+`

`+Pv(i.getShaderSource(e),o)}else return r}function kv(i,e){let t=Iv(e);return[`vec4 ${i}( vec4 value ) {`,`	return ${t[1]}( vec4( ${t[0]} * value.rgb, value.a ) );`,"}"].join(`
`)}var Lv={[cu]:"Linear",[uu]:"Reinhard",[hu]:"Cineon",[du]:"ACESFilmic",[pu]:"AgX",[mu]:"Neutral",[fu]:"Custom"};function Nv(i,e){let t=Lv[e];return t===void 0?(Ge("WebGLProgram: Unsupported toneMapping:",e),"vec3 "+i+"( vec3 color ) { return LinearToneMapping( color ); }"):"vec3 "+i+"( vec3 color ) { return "+t+"ToneMapping( color ); }"}var Vl=new P;function Dv(){at.getLuminanceCoefficients(Vl);let i=Vl.x.toFixed(4),e=Vl.y.toFixed(4),t=Vl.z.toFixed(4);return["float luminance( const in vec3 rgb ) {",`	const vec3 weights = vec3( ${i}, ${e}, ${t} );`,"	return dot( weights, rgb );","}"].join(`
`)}function Uv(i){return[i.extensionClipCullDistance?"#extension GL_ANGLE_clip_cull_distance : require":"",i.extensionMultiDraw?"#extension GL_ANGLE_multi_draw : require":""].filter(ma).join(`
`)}function Ov(i){let e=[];for(let t in i){let n=i[t];n!==!1&&e.push("#define "+t+" "+n)}return e.join(`
`)}function Fv(i,e){let t={},n=i.getProgramParameter(e,i.ACTIVE_ATTRIBUTES);for(let s=0;s<n;s++){let r=i.getActiveAttrib(e,s),a=r.name,o=1;r.type===i.FLOAT_MAT2&&(o=2),r.type===i.FLOAT_MAT3&&(o=3),r.type===i.FLOAT_MAT4&&(o=4),t[a]={type:r.type,location:i.getAttribLocation(e,a),locationSize:o}}return t}function ma(i){return i!==""}function Tf(i,e){let t=e.numSpotLightShadows+e.numSpotLightMaps-e.numSpotLightShadowsWithMaps;return i.replace(/NUM_SUN_LIGHTS/g,e.numSunLights).replace(/NUM_DIR_LIGHTS/g,e.numDirLights).replace(/NUM_SPOT_LIGHTS/g,e.numSpotLights).replace(/NUM_SPOT_LIGHT_MAPS/g,e.numSpotLightMaps).replace(/NUM_SPOT_LIGHT_COORDS/g,t).replace(/NUM_RECT_AREA_LIGHTS/g,e.numRectAreaLights).replace(/NUM_POINT_LIGHTS/g,e.numPointLights).replace(/NUM_HEMI_LIGHTS/g,e.numHemiLights).replace(/NUM_SUN_LIGHT_SHADOWS/g,e.numSunLightShadows).replace(/NUM_DIR_LIGHT_SHADOWS/g,e.numDirLightShadows).replace(/NUM_SPOT_LIGHT_SHADOWS_WITH_MAPS/g,e.numSpotLightShadowsWithMaps).replace(/NUM_SPOT_LIGHT_SHADOWS/g,e.numSpotLightShadows).replace(/NUM_POINT_LIGHT_SHADOWS/g,e.numPointLightShadows).replace(/NUM_LIGHT_PROBE_GRIDS/g,e.numLightProbeGrids)}function wf(i,e){return i.replace(/NUM_CLIPPING_PLANES/g,e.numClippingPlanes).replace(/UNION_CLIPPING_PLANES/g,e.numClippingPlanes-e.numClipIntersection)}var Bv=/^[ \t]*#include +<([\w\d./]+)>/gm;function Ku(i){return i.replace(Bv,zv)}function zv(i,e){let t=Je[e];if(t===void 0)throw new Error("THREE.WebGLProgram: Can not resolve #include <"+e+">");return Ku(t)}var Hv=/#pragma unroll_loop_start\s+for\s*\(\s*int\s+i\s*=\s*(\d+)\s*;\s*i\s*<\s*(\d+)\s*;\s*i\s*\+\+\s*\)\s*{([\s\S]+?)}\s+#pragma unroll_loop_end/g;function Af(i){return i.replace(Hv,Gv)}function Gv(i,e,t,n){let s="";for(let r=parseInt(e);r<parseInt(t);r++)s+=n.replace(/\[\s*i\s*\]/g,"[ "+r+" ]").replace(/UNROLLED_LOOP_INDEX/g,r);return s}function Rf(i){let e=`precision ${i.precision} float;
	precision ${i.precision} int;
	precision ${i.precision} sampler2D;
	precision ${i.precision} samplerCube;
	precision ${i.precision} sampler3D;
	precision ${i.precision} sampler2DArray;
	precision ${i.precision} sampler2DShadow;
	precision ${i.precision} samplerCubeShadow;
	precision ${i.precision} sampler2DArrayShadow;
	precision ${i.precision} isampler2D;
	precision ${i.precision} isampler3D;
	precision ${i.precision} isamplerCube;
	precision ${i.precision} isampler2DArray;
	precision ${i.precision} usampler2D;
	precision ${i.precision} usampler3D;
	precision ${i.precision} usamplerCube;
	precision ${i.precision} usampler2DArray;
	`;return i.precision==="highp"?e+=`
#define HIGH_PRECISION`:i.precision==="mediump"?e+=`
#define MEDIUM_PRECISION`:i.precision==="lowp"&&(e+=`
#define LOW_PRECISION`),e}var Vv={[is]:"SHADOWMAP_TYPE_PCF",[qs]:"SHADOWMAP_TYPE_VSM"};function Wv(i){return Vv[i.shadowMapType]||"SHADOWMAP_TYPE_BASIC"}var Xv={[Di]:"ENVMAP_MODE_REFRACTION"};function Kv(i){return i.envMap===!1?"ENVMAP_MODE_REFLECTION":Xv[i.envMapMode]||"ENVMAP_MODE_REFLECTION"}var qv={[nl]:"ENVMAP_BLENDING_MULTIPLY",[Bd]:"ENVMAP_BLENDING_MIX",[zd]:"ENVMAP_BLENDING_ADD"};function Yv(i){return i.envMap===!1?"ENVMAP_BLENDING_NONE":qv[i.combine]||"ENVMAP_BLENDING_NONE"}function $v(i,e,t,n){let s=i.getContext(),r=t.defines,a=t.vertexShader,o=t.fragmentShader,l=Wv(t),c=t.envMapPMREM===!0?"ENVMAP_TYPE_PMREM":"ENVMAP_TYPE_CUBE",u=Kv(t),h=Yv(t),d=Uv(t),f=Ov(r),g=s.createProgram(),y,m,p=t.glslVersion?"#version "+t.glslVersion+`
`:"";t.isRawShaderMaterial?(y=["#define SHADER_TYPE "+t.shaderType,"#define SHADER_NAME "+t.shaderName,f].filter(ma).join(`
`),y.length>0&&(y+=`
`),m=["#define SHADER_TYPE "+t.shaderType,"#define SHADER_NAME "+t.shaderName,f].filter(ma).join(`
`),m.length>0&&(m+=`
`)):(y=[Rf(t),"#define SHADER_TYPE "+t.shaderType,"#define SHADER_NAME "+t.shaderName,f,t.extensionClipCullDistance?"#define USE_CLIP_DISTANCE":"",t.batching?"#define USE_BATCHING":"",t.batchingColor?"#define USE_BATCHING_COLOR":"",t.instancing?"#define USE_INSTANCING":"",t.instancingColor?"#define USE_INSTANCING_COLOR":"",t.instancingMorph?"#define USE_INSTANCING_MORPH":"",t.useFog&&t.fog?"#define USE_FOG":"",t.useFog&&t.fogExp2?"#define FOG_EXP2":"",t.map?"#define USE_MAP":"",t.envMap?"#define USE_ENVMAP":"",t.envMap?"#define "+u:"",t.lightMap?"#define USE_LIGHTMAP":"",t.aoMap?"#define USE_AOMAP":"",t.bumpMap?"#define USE_BUMPMAP":"",t.normalMap?"#define USE_NORMALMAP":"",t.normalMapObjectSpace?"#define USE_NORMALMAP_OBJECTSPACE":"",t.normalMapTangentSpace?"#define USE_NORMALMAP_TANGENTSPACE":"",t.displacementMap?"#define USE_DISPLACEMENTMAP":"",t.emissiveMap?"#define USE_EMISSIVEMAP":"",t.anisotropy?"#define USE_ANISOTROPY":"",t.anisotropyMap?"#define USE_ANISOTROPYMAP":"",t.clearcoatMap?"#define USE_CLEARCOATMAP":"",t.clearcoatRoughnessMap?"#define USE_CLEARCOAT_ROUGHNESSMAP":"",t.clearcoatNormalMap?"#define USE_CLEARCOAT_NORMALMAP":"",t.diffuseRoughnessMap?"#define USE_DIFFUSE_ROUGHNESSMAP":"",t.iridescenceMap?"#define USE_IRIDESCENCEMAP":"",t.iridescenceThicknessMap?"#define USE_IRIDESCENCE_THICKNESSMAP":"",t.specularMap?"#define USE_SPECULARMAP":"",t.specularColorMap?"#define USE_SPECULAR_COLORMAP":"",t.specularIntensityMap?"#define USE_SPECULAR_INTENSITYMAP":"",t.roughnessMap?"#define USE_ROUGHNESSMAP":"",t.metalnessMap?"#define USE_METALNESSMAP":"",t.alphaMap?"#define USE_ALPHAMAP":"",t.alphaHash?"#define USE_ALPHAHASH":"",t.transmission?"#define USE_TRANSMISSION":"",t.transmissionMap?"#define USE_TRANSMISSIONMAP":"",t.thicknessMap?"#define USE_THICKNESSMAP":"",t.sheenColorMap?"#define USE_SHEEN_COLORMAP":"",t.sheenRoughnessMap?"#define USE_SHEEN_ROUGHNESSMAP":"",t.mapUv?"#define MAP_UV "+t.mapUv:"",t.alphaMapUv?"#define ALPHAMAP_UV "+t.alphaMapUv:"",t.lightMapUv?"#define LIGHTMAP_UV "+t.lightMapUv:"",t.aoMapUv?"#define AOMAP_UV "+t.aoMapUv:"",t.emissiveMapUv?"#define EMISSIVEMAP_UV "+t.emissiveMapUv:"",t.bumpMapUv?"#define BUMPMAP_UV "+t.bumpMapUv:"",t.normalMapUv?"#define NORMALMAP_UV "+t.normalMapUv:"",t.displacementMapUv?"#define DISPLACEMENTMAP_UV "+t.displacementMapUv:"",t.metalnessMapUv?"#define METALNESSMAP_UV "+t.metalnessMapUv:"",t.roughnessMapUv?"#define ROUGHNESSMAP_UV "+t.roughnessMapUv:"",t.anisotropyMapUv?"#define ANISOTROPYMAP_UV "+t.anisotropyMapUv:"",t.clearcoatMapUv?"#define CLEARCOATMAP_UV "+t.clearcoatMapUv:"",t.clearcoatNormalMapUv?"#define CLEARCOAT_NORMALMAP_UV "+t.clearcoatNormalMapUv:"",t.clearcoatRoughnessMapUv?"#define CLEARCOAT_ROUGHNESSMAP_UV "+t.clearcoatRoughnessMapUv:"",t.diffuseRoughnessMapUv?"#define DIFFUSE_ROUGHNESSMAP_UV "+t.diffuseRoughnessMapUv:"",t.iridescenceMapUv?"#define IRIDESCENCEMAP_UV "+t.iridescenceMapUv:"",t.iridescenceThicknessMapUv?"#define IRIDESCENCE_THICKNESSMAP_UV "+t.iridescenceThicknessMapUv:"",t.sheenColorMapUv?"#define SHEEN_COLORMAP_UV "+t.sheenColorMapUv:"",t.sheenRoughnessMapUv?"#define SHEEN_ROUGHNESSMAP_UV "+t.sheenRoughnessMapUv:"",t.specularMapUv?"#define SPECULARMAP_UV "+t.specularMapUv:"",t.specularColorMapUv?"#define SPECULAR_COLORMAP_UV "+t.specularColorMapUv:"",t.specularIntensityMapUv?"#define SPECULAR_INTENSITYMAP_UV "+t.specularIntensityMapUv:"",t.transmissionMapUv?"#define TRANSMISSIONMAP_UV "+t.transmissionMapUv:"",t.thicknessMapUv?"#define THICKNESSMAP_UV "+t.thicknessMapUv:"",t.vertexTangents&&t.flatShading===!1?"#define USE_TANGENT":"",t.vertexNormals?"#define HAS_NORMAL":"",t.vertexColors?"#define USE_COLOR":"",t.vertexAlphas?"#define USE_COLOR_ALPHA":"",t.vertexUv1s?"#define USE_UV1":"",t.vertexUv2s?"#define USE_UV2":"",t.vertexUv3s?"#define USE_UV3":"",t.pointsUvs?"#define USE_POINTS_UV":"",t.flatShading?"#define FLAT_SHADED":"",t.skinning?"#define USE_SKINNING":"",t.morphTargets?"#define USE_MORPHTARGETS":"",t.morphNormals&&t.flatShading===!1?"#define USE_MORPHNORMALS":"",t.morphColors?"#define USE_MORPHCOLORS":"",t.morphTargetsCount>0?"#define MORPHTARGETS_TEXTURE_STRIDE "+t.morphTextureStride:"",t.morphTargetsCount>0?"#define MORPHTARGETS_COUNT "+t.morphTargetsCount:"",t.doubleSided?"#define DOUBLE_SIDED":"",t.flipSided?"#define FLIP_SIDED":"",t.shadowMapEnabled?"#define USE_SHADOWMAP":"",t.shadowMapEnabled?"#define "+l:"",t.sizeAttenuation?"#define USE_SIZEATTENUATION":"",t.logarithmicDepthBuffer?"#define USE_LOGARITHMIC_DEPTH_BUFFER":"",t.reversedDepthBuffer?"#define USE_REVERSED_DEPTH_BUFFER":"","uniform mat4 modelMatrix;","uniform mat4 modelViewMatrix;","uniform mat4 projectionMatrix;","uniform mat4 viewMatrix;","uniform mat3 normalMatrix;","uniform vec3 cameraPosition;","uniform bool isOrthographic;","#ifdef USE_INSTANCING","	attribute mat4 instanceMatrix;","#endif","#ifdef USE_INSTANCING_COLOR","	attribute vec3 instanceColor;","#endif","#ifdef USE_INSTANCING_MORPH","	uniform sampler2D morphTexture;","#endif","attribute vec3 position;","attribute vec3 normal;","attribute vec2 uv;","#ifdef USE_UV1","	attribute vec2 uv1;","#endif","#ifdef USE_UV2","	attribute vec2 uv2;","#endif","#ifdef USE_UV3","	attribute vec2 uv3;","#endif","#ifdef USE_TANGENT","	attribute vec4 tangent;","#endif","#if defined( USE_COLOR_ALPHA )","	attribute vec4 color;","#elif defined( USE_COLOR )","	attribute vec3 color;","#endif","#ifdef USE_SKINNING","	attribute vec4 skinIndex;","	attribute vec4 skinWeight;","#endif",`
`].filter(ma).join(`
`),m=[Rf(t),"#define SHADER_TYPE "+t.shaderType,"#define SHADER_NAME "+t.shaderName,f,t.useFog&&t.fog?"#define USE_FOG":"",t.useFog&&t.fogExp2?"#define FOG_EXP2":"",t.alphaToCoverage?"#define ALPHA_TO_COVERAGE":"",t.map?"#define USE_MAP":"",t.matcap?"#define USE_MATCAP":"",t.envMap?"#define USE_ENVMAP":"",t.envMap?"#define "+c:"",t.envMap?"#define "+u:"",t.envMap?"#define "+h:"",t.envMapPMREM?"#define ENVMAP_MAX_LOD "+t.envMapMaxLod+".0":"",t.envMapPMREM?"#define ENVMAP_SIZE "+t.envMapSize+".0":"",t.lightMap?"#define USE_LIGHTMAP":"",t.aoMap?"#define USE_AOMAP":"",t.bumpMap?"#define USE_BUMPMAP":"",t.normalMap?"#define USE_NORMALMAP":"",t.normalMapObjectSpace?"#define USE_NORMALMAP_OBJECTSPACE":"",t.normalMapTangentSpace?"#define USE_NORMALMAP_TANGENTSPACE":"",t.packedNormalMap?"#define USE_PACKED_NORMALMAP":"",t.emissiveMap?"#define USE_EMISSIVEMAP":"",t.anisotropy?"#define USE_ANISOTROPY":"",t.anisotropyMap?"#define USE_ANISOTROPYMAP":"",t.clearcoat?"#define USE_CLEARCOAT":"",t.clearcoatMap?"#define USE_CLEARCOATMAP":"",t.clearcoatRoughnessMap?"#define USE_CLEARCOAT_ROUGHNESSMAP":"",t.clearcoatNormalMap?"#define USE_CLEARCOAT_NORMALMAP":"",t.diffuseRoughness?"#define USE_DIFFUSE_ROUGHNESS":"",t.diffuseRoughnessMap?"#define USE_DIFFUSE_ROUGHNESSMAP":"",t.dispersion?"#define USE_DISPERSION":"",t.retroreflection?"#define USE_RETROREFLECTION":"",t.iridescence?"#define USE_IRIDESCENCE":"",t.iridescenceMap?"#define USE_IRIDESCENCEMAP":"",t.iridescenceThicknessMap?"#define USE_IRIDESCENCE_THICKNESSMAP":"",t.specularMap?"#define USE_SPECULARMAP":"",t.specularColorMap?"#define USE_SPECULAR_COLORMAP":"",t.specularIntensityMap?"#define USE_SPECULAR_INTENSITYMAP":"",t.roughnessMap?"#define USE_ROUGHNESSMAP":"",t.metalnessMap?"#define USE_METALNESSMAP":"",t.alphaMap?"#define USE_ALPHAMAP":"",t.alphaTest?"#define USE_ALPHATEST":"",t.alphaHash?"#define USE_ALPHAHASH":"",t.sheen?"#define USE_SHEEN":"",t.sheenColorMap?"#define USE_SHEEN_COLORMAP":"",t.sheenRoughnessMap?"#define USE_SHEEN_ROUGHNESSMAP":"",t.transmission?"#define USE_TRANSMISSION":"",t.transmissionMap?"#define USE_TRANSMISSIONMAP":"",t.thicknessMap?"#define USE_THICKNESSMAP":"",t.vertexTangents&&t.flatShading===!1?"#define USE_TANGENT":"",t.vertexColors||t.instancingColor?"#define USE_COLOR":"",t.vertexAlphas||t.batchingColor?"#define USE_COLOR_ALPHA":"",t.vertexUv1s?"#define USE_UV1":"",t.vertexUv2s?"#define USE_UV2":"",t.vertexUv3s?"#define USE_UV3":"",t.pointsUvs?"#define USE_POINTS_UV":"",t.gradientMap?"#define USE_GRADIENTMAP":"",t.flatShading?"#define FLAT_SHADED":"",t.doubleSided?"#define DOUBLE_SIDED":"",t.flipSided?"#define FLIP_SIDED":"",t.shadowMapEnabled?"#define USE_SHADOWMAP":"",t.shadowMapEnabled?"#define "+l:"",t.premultipliedAlpha?"#define PREMULTIPLIED_ALPHA":"",t.decodeVideoTexture?"#define DECODE_VIDEO_TEXTURE":"",t.decodeVideoTextureEmissive?"#define DECODE_VIDEO_TEXTURE_EMISSIVE":"",t.logarithmicDepthBuffer?"#define USE_LOGARITHMIC_DEPTH_BUFFER":"",t.reversedDepthBuffer?"#define USE_REVERSED_DEPTH_BUFFER":"","uniform mat4 viewMatrix;","uniform vec3 cameraPosition;","uniform bool isOrthographic;",t.toneMapping!==Zn?"#define TONE_MAPPING":"",t.toneMapping!==Zn?Je.tonemapping_pars_fragment:"",t.toneMapping!==Zn?Nv("toneMapping",t.toneMapping):"",t.dithering?"#define DITHERING":"",t.opaque?"#define OPAQUE":"",Je.colorspace_pars_fragment,kv("linearToOutputTexel",t.outputColorSpace),Dv(),t.useDepthPacking?"#define DEPTH_PACKING "+t.depthPacking:"",`
`].filter(ma).join(`
`)),a=Ku(a),a=Tf(a,t),a=wf(a,t),o=Ku(o),o=Tf(o,t),o=wf(o,t),a=Af(a),o=Af(o),t.isRawShaderMaterial!==!0&&(p=`#version 300 es
`,y=[d,"#define attribute in","#define varying out","#define texture2D texture"].join(`
`)+`
`+y,m=["#define varying in",t.glslVersion===Cu?"":"layout(location = 0) out highp vec4 pc_fragColor;",t.glslVersion===Cu?"":"#define gl_FragColor pc_fragColor","#define gl_FragDepthEXT gl_FragDepth","#define texture2D texture","#define textureCube texture","#define texture2DProj textureProj","#define texture2DLodEXT textureLod","#define texture2DProjLodEXT textureProjLod","#define textureCubeLodEXT textureLod","#define texture2DGradEXT textureGrad","#define texture2DProjGradEXT textureProjGrad","#define textureCubeGradEXT textureGrad"].join(`
`)+`
`+m);let x=p+y+a,T=p+m+o,M=Mf(s,s.VERTEX_SHADER,x),w=Mf(s,s.FRAGMENT_SHADER,T);s.attachShader(g,M),s.attachShader(g,w),t.index0AttributeName!==void 0?s.bindAttribLocation(g,0,t.index0AttributeName):t.hasPositionAttribute===!0&&s.bindAttribLocation(g,0,"position"),s.linkProgram(g);function S(R){if(i.debug.checkShaderErrors){let D=s.getProgramInfoLog(g)||"",O=s.getShaderInfoLog(M)||"",I=s.getShaderInfoLog(w)||"",U=D.trim(),F=O.trim(),X=I.trim(),B=!0,j=!0;if(s.getProgramParameter(g,s.LINK_STATUS)===!1)if(B=!1,typeof i.debug.onShaderError=="function")i.debug.onShaderError(s,g,M,w);else{let W=Ef(s,M,"vertex"),ee=Ef(s,w,"fragment");Fe("WebGLProgram: Shader Error "+s.getError()+" - VALIDATE_STATUS "+s.getProgramParameter(g,s.VALIDATE_STATUS)+`

Material Name: `+R.name+`
Material Type: `+R.type+`

Program Info Log: `+U+`
`+W+`
`+ee)}else U!==""?Ge("WebGLProgram: Program Info Log:",U):(F===""||X==="")&&(j=!1);j&&(R.diagnostics={runnable:B,programLog:U,vertexShader:{log:F,prefix:y},fragmentShader:{log:X,prefix:m}})}s.deleteShader(M),s.deleteShader(w),v=new Zs(s,g),E=Fv(s,g)}let v;this.getUniforms=function(){return v===void 0&&S(this),v};let E;this.getAttributes=function(){return E===void 0&&S(this),E};let k=t.rendererExtensionParallelShaderCompile===!1;return this.isReady=function(){return k===!1&&(k=s.getProgramParameter(g,Rv)),k},this.destroy=function(){n.releaseStatesOfProgram(this),s.deleteProgram(g),this.program=void 0},this.type=t.shaderType,this.name=t.shaderName,this.id=Cv++,this.cacheKey=e,this.usedTimes=1,this.program=g,this.vertexShader=M,this.fragmentShader=w,this}var Zv=0,qu=class{constructor(){this.shaderCache=new Map,this.materialCache=new Map}update(e,t,n){let s=this._getShaderCacheForMaterial(e);return s.has(t)===!1&&(s.add(t),t.usedTimes++),s.has(n)===!1&&(s.add(n),n.usedTimes++),this}remove(e){let t=this.materialCache.get(e);for(let n of t)n.usedTimes--,n.usedTimes===0&&this.shaderCache.delete(n.code);return this.materialCache.delete(e),this}getVertexShaderStage(e){return this._getShaderStage(e.vertexShader)}getFragmentShaderStage(e){return this._getShaderStage(e.fragmentShader)}dispose(){this.shaderCache.clear(),this.materialCache.clear()}_getShaderCacheForMaterial(e){let t=this.materialCache,n=t.get(e);return n===void 0&&(n=new Set,t.set(e,n)),n}_getShaderStage(e){let t=this.shaderCache,n=t.get(e);return n===void 0&&(n=new Yu(e),t.set(e,n)),n}},Yu=class{constructor(e){this.id=Zv++,this.code=e,this.usedTimes=0}};function Jv(i){return i===Ui||i===ha||i===da}function jv(i,e,t,n,s,r){let a=new Bs,o=new qu,l=new Set,c=[],u=new Map,h=n.logarithmicDepthBuffer,d={MeshDepthMaterial:"depth",MeshDistanceMaterial:"distance",MeshNormalMaterial:"normal",MeshBasicMaterial:"basic",MeshLambertMaterial:"lambert",MeshPhongMaterial:"phong",MeshToonMaterial:"toon",MeshStandardMaterial:"physical",MeshPhysicalMaterial:"physical",MeshMatcapMaterial:"matcap",LineBasicMaterial:"basic",LineDashedMaterial:"dashed",PointsMaterial:"points",ShadowMaterial:"shadow",SpriteMaterial:"sprite"};function f(v){return l.add(v),v===0?"uv":`uv${v}`}function g(v,E,k,R,D,O){let I=R.fog,U=D.geometry,F=v.isMeshStandardMaterial||v.isMeshLambertMaterial||v.isMeshPhongMaterial?R.environment:null,X=v.isMeshStandardMaterial||v.isMeshLambertMaterial&&!v.envMap||v.isMeshPhongMaterial&&!v.envMap,B=e.get(v.envMap||F,X),j=d[v.type],W=n.precision;v.precision!==null&&(W=n.getMaxPrecision(v.precision),W!==v.precision&&Ge("WebGLProgram.getParameters:",v.precision,"not supported, using",W,"instead."));let ee=U.morphAttributes.position||U.morphAttributes.normal||U.morphAttributes.color,oe=ee!==void 0?ee.length:0,Ee=0;U.morphAttributes.position!==void 0&&(Ee=1),U.morphAttributes.normal!==void 0&&(Ee=2),U.morphAttributes.color!==void 0&&(Ee=3);let Ke,Y,ve,we;if(j){let be=Qn[j];Ke=be.vertexShader,Y=be.fragmentShader}else{Ke=v.vertexShader,Y=v.fragmentShader;let be=o.getVertexShaderStage(v),$e=o.getFragmentShaderStage(v);o.update(v,be,$e),ve=be.id,we=$e.id}let Ue=i.getRenderTarget(),xe=i.state.buffers.depth.getReversed(),Oe=D.isInstancedMesh===!0,Mt=D.isBatchedMesh===!0,Be=!!v.map,je=!!v.matcap,ot=!!B,te=ot&&B.isPMREMTexture===!0,he=!!v.aoMap,le=!!v.lightMap,Te=!!v.bumpMap&&v.wireframe===!1,ge=!!v.normalMap,qe=!!v.displacementMap,Ne=!!v.emissiveMap,tt=!!v.metalnessMap,st=!!v.roughnessMap,ct=v.anisotropy>0,N=v.clearcoat>0,It=v.diffuseRoughness>0,nt=v.dispersion>0,pt=v.retroreflectivity>0,ce=v.iridescence>0,At=v.sheen>0,ze=v.transmission>0,We=ct&&!!v.anisotropyMap,A=N&&!!v.clearcoatMap,_=N&&!!v.clearcoatNormalMap,z=N&&!!v.clearcoatRoughnessMap,ie=It&&!!v.diffuseRoughnessMap,Q=ce&&!!v.iridescenceMap,ue=ce&&!!v.iridescenceThicknessMap,fe=At&&!!v.sheenColorMap,$=At&&!!v.sheenRoughnessMap,Z=!!v.specularMap,de=!!v.specularColorMap,Re=!!v.specularIntensityMap,C=ze&&!!v.transmissionMap,q=ze&&!!v.thicknessMap,se=!!v.gradientMap,ae=!!v.alphaMap,ye=v.alphaTest>0,_e=!!v.alphaHash,He=!!v.extensions,re=Zn;v.toneMapped&&(Ue===null||Ue.isXRRenderTarget===!0)&&(re=i.toneMapping);let Ye=te?B.isCompressedCubeTexture?B.image[0].mipmaps:B.mipmaps:null,ke={shaderID:j,shaderType:v.type,shaderName:v.name,vertexShader:Ke,fragmentShader:Y,defines:v.defines,customVertexShaderID:ve,customFragmentShaderID:we,isRawShaderMaterial:v.isRawShaderMaterial===!0,glslVersion:v.glslVersion,precision:W,batching:Mt,batchingColor:Mt&&D._colorsTexture!==null,instancing:Oe,instancingColor:Oe&&D.instanceColor!==null,instancingMorph:Oe&&D.morphTexture!==null,outputColorSpace:Ue===null?i.outputColorSpace:Ue.isXRRenderTarget===!0?Ue.texture.colorSpace:at.workingColorSpace,alphaToCoverage:!!v.alphaToCoverage,map:Be,matcap:je,envMap:ot,envMapMode:ot&&B.mapping,envMapPMREM:te,envMapMaxLod:te?Ye.length-1:null,envMapSize:te?Ye[0].width:null,aoMap:he,lightMap:le,bumpMap:Te,normalMap:ge,displacementMap:qe,emissiveMap:Ne,normalMapObjectSpace:ge&&v.normalMapType===Vd,normalMapTangentSpace:ge&&v.normalMapType===fa,packedNormalMap:ge&&v.normalMapType===fa&&Jv(v.normalMap.format),metalnessMap:tt,roughnessMap:st,anisotropy:ct,anisotropyMap:We,clearcoat:N,clearcoatMap:A,clearcoatNormalMap:_,clearcoatRoughnessMap:z,diffuseRoughness:It,diffuseRoughnessMap:ie,dispersion:nt,retroreflection:pt,iridescence:ce,iridescenceMap:Q,iridescenceThicknessMap:ue,sheen:At,sheenColorMap:fe,sheenRoughnessMap:$,specularMap:Z,specularColorMap:de,specularIntensityMap:Re,transmission:ze,transmissionMap:C,thicknessMap:q,gradientMap:se,opaque:v.transparent===!1&&v.blending===Ys&&v.alphaToCoverage===!1,alphaMap:ae,alphaTest:ye,alphaHash:_e,combine:v.combine,mapUv:Be&&f(v.map.channel),aoMapUv:he&&f(v.aoMap.channel),lightMapUv:le&&f(v.lightMap.channel),bumpMapUv:Te&&f(v.bumpMap.channel),normalMapUv:ge&&f(v.normalMap.channel),displacementMapUv:qe&&f(v.displacementMap.channel),emissiveMapUv:Ne&&f(v.emissiveMap.channel),metalnessMapUv:tt&&f(v.metalnessMap.channel),roughnessMapUv:st&&f(v.roughnessMap.channel),anisotropyMapUv:We&&f(v.anisotropyMap.channel),clearcoatMapUv:A&&f(v.clearcoatMap.channel),clearcoatNormalMapUv:_&&f(v.clearcoatNormalMap.channel),clearcoatRoughnessMapUv:z&&f(v.clearcoatRoughnessMap.channel),diffuseRoughnessMapUv:ie&&f(v.diffuseRoughnessMap.channel),iridescenceMapUv:Q&&f(v.iridescenceMap.channel),iridescenceThicknessMapUv:ue&&f(v.iridescenceThicknessMap.channel),sheenColorMapUv:fe&&f(v.sheenColorMap.channel),sheenRoughnessMapUv:$&&f(v.sheenRoughnessMap.channel),specularMapUv:Z&&f(v.specularMap.channel),specularColorMapUv:de&&f(v.specularColorMap.channel),specularIntensityMapUv:Re&&f(v.specularIntensityMap.channel),transmissionMapUv:C&&f(v.transmissionMap.channel),thicknessMapUv:q&&f(v.thicknessMap.channel),alphaMapUv:ae&&f(v.alphaMap.channel),vertexTangents:!!U.attributes.tangent&&(ge||ct),vertexNormals:!!U.attributes.normal,vertexColors:v.vertexColors,vertexAlphas:v.vertexColors===!0&&!!U.attributes.color&&U.attributes.color.itemSize===4,pointsUvs:D.isPoints===!0&&!!U.attributes.uv&&(Be||ae),fog:!!I,useFog:v.fog===!0,fogExp2:!!I&&I.isFogExp2,flatShading:v.wireframe===!1&&(v.flatShading===!0||U.attributes.normal===void 0&&ge===!1&&(v.isMeshLambertMaterial||v.isMeshPhongMaterial||v.isMeshStandardMaterial||v.isMeshPhysicalMaterial)),sizeAttenuation:v.sizeAttenuation===!0,logarithmicDepthBuffer:h,reversedDepthBuffer:xe,skinning:D.isSkinnedMesh===!0,hasPositionAttribute:U.attributes.position!==void 0,morphTargets:U.morphAttributes.position!==void 0,morphNormals:U.morphAttributes.normal!==void 0,morphColors:U.morphAttributes.color!==void 0,morphTargetsCount:oe,morphTextureStride:Ee,numSunLights:E.sun.length,numDirLights:E.directional.length,numPointLights:E.point.length,numSpotLights:E.spot.length,numSpotLightMaps:E.spotLightMap.length,numRectAreaLights:E.rectArea.length,numHemiLights:E.hemi.length,numSunLightShadows:E.sunShadowMap.length,numDirLightShadows:E.directionalShadowMap.length,numPointLightShadows:E.pointShadowMap.length,numSpotLightShadows:E.spotShadowMap.length,numSpotLightShadowsWithMaps:E.numSpotLightShadowsWithMaps,numLightProbeGrids:O.filter(be=>be.texture!==null).length,numClippingPlanes:r.numPlanes,numClipIntersection:r.numIntersection,dithering:v.dithering,shadowMapEnabled:i.shadowMap.enabled&&k.length>0,shadowMapType:i.shadowMap.type,toneMapping:re,decodeVideoTexture:Be&&v.map.isVideoTexture===!0&&at.getTransfer(v.map.colorSpace)===ht,decodeVideoTextureEmissive:Ne&&v.emissiveMap.isVideoTexture===!0&&at.getTransfer(v.emissiveMap.colorSpace)===ht,premultipliedAlpha:v.premultipliedAlpha,doubleSided:v.side===rn,flipSided:v.side===sn,useDepthPacking:v.depthPacking>=0,depthPacking:v.depthPacking||0,index0AttributeName:v.index0AttributeName,extensionClipCullDistance:He&&v.extensions.clipCullDistance===!0&&t.has("WEBGL_clip_cull_distance"),extensionMultiDraw:(He&&v.extensions.multiDraw===!0||Mt)&&t.has("WEBGL_multi_draw"),rendererExtensionParallelShaderCompile:t.has("KHR_parallel_shader_compile"),customProgramCacheKey:v.customProgramCacheKey()};return ke.vertexUv1s=l.has(1),ke.vertexUv2s=l.has(2),ke.vertexUv3s=l.has(3),l.clear(),ke}function y(v){let E=[];if(v.shaderID?E.push(v.shaderID):(E.push(v.customVertexShaderID),E.push(v.customFragmentShaderID)),v.defines!==void 0)for(let k in v.defines)E.push(k),E.push(v.defines[k]);return v.isRawShaderMaterial===!1&&(m(E,v),p(E,v)),E.push(v.customProgramCacheKey),E.join()}function m(v,E){v.push(E.precision),v.push(E.outputColorSpace),v.push(E.envMapMode),v.push(E.envMapPMREM),v.push(E.envMapMaxLod),v.push(E.envMapSize),v.push(E.mapUv),v.push(E.alphaMapUv),v.push(E.lightMapUv),v.push(E.aoMapUv),v.push(E.bumpMapUv),v.push(E.normalMapUv),v.push(E.displacementMapUv),v.push(E.emissiveMapUv),v.push(E.metalnessMapUv),v.push(E.roughnessMapUv),v.push(E.anisotropyMapUv),v.push(E.clearcoatMapUv),v.push(E.clearcoatNormalMapUv),v.push(E.clearcoatRoughnessMapUv),v.push(E.diffuseRoughnessMapUv),v.push(E.iridescenceMapUv),v.push(E.iridescenceThicknessMapUv),v.push(E.sheenColorMapUv),v.push(E.sheenRoughnessMapUv),v.push(E.specularMapUv),v.push(E.specularColorMapUv),v.push(E.specularIntensityMapUv),v.push(E.transmissionMapUv),v.push(E.thicknessMapUv),v.push(E.combine),v.push(E.fogExp2),v.push(E.sizeAttenuation),v.push(E.morphTargetsCount),v.push(E.numSunLights),v.push(E.numDirLights),v.push(E.numPointLights),v.push(E.numSpotLights),v.push(E.numSpotLightMaps),v.push(E.numHemiLights),v.push(E.numRectAreaLights),v.push(E.numSunLightShadows),v.push(E.numDirLightShadows),v.push(E.numPointLightShadows),v.push(E.numSpotLightShadows),v.push(E.numSpotLightShadowsWithMaps),v.push(E.numLightProbeGrids),v.push(E.shadowMapType),v.push(E.toneMapping),v.push(E.numClippingPlanes),v.push(E.numClipIntersection),v.push(E.depthPacking)}function p(v,E){a.disableAll(),E.instancing&&a.enable(0),E.instancingColor&&a.enable(1),E.instancingMorph&&a.enable(2),E.matcap&&a.enable(3),E.envMap&&a.enable(4),E.normalMapObjectSpace&&a.enable(5),E.normalMapTangentSpace&&a.enable(6),E.clearcoat&&a.enable(7),E.iridescence&&a.enable(8),E.alphaTest&&a.enable(9),E.vertexColors&&a.enable(10),E.vertexAlphas&&a.enable(11),E.vertexUv1s&&a.enable(12),E.vertexUv2s&&a.enable(13),E.vertexUv3s&&a.enable(14),E.vertexTangents&&a.enable(15),E.anisotropy&&a.enable(16),E.alphaHash&&a.enable(17),E.batching&&a.enable(18),E.dispersion&&a.enable(19),E.retroreflection&&a.enable(24),E.diffuseRoughness&&a.enable(25),E.batchingColor&&a.enable(20),E.gradientMap&&a.enable(21),E.packedNormalMap&&a.enable(22),E.vertexNormals&&a.enable(23),v.push(a.mask),a.disableAll(),E.fog&&a.enable(0),E.useFog&&a.enable(1),E.flatShading&&a.enable(2),E.logarithmicDepthBuffer&&a.enable(3),E.reversedDepthBuffer&&a.enable(4),E.skinning&&a.enable(5),E.morphTargets&&a.enable(6),E.morphNormals&&a.enable(7),E.morphColors&&a.enable(8),E.premultipliedAlpha&&a.enable(9),E.shadowMapEnabled&&a.enable(10),E.doubleSided&&a.enable(11),E.flipSided&&a.enable(12),E.useDepthPacking&&a.enable(13),E.dithering&&a.enable(14),E.transmission&&a.enable(15),E.sheen&&a.enable(16),E.opaque&&a.enable(17),E.pointsUvs&&a.enable(18),E.decodeVideoTexture&&a.enable(19),E.decodeVideoTextureEmissive&&a.enable(20),E.alphaToCoverage&&a.enable(21),E.numLightProbeGrids>0&&a.enable(22),E.hasPositionAttribute&&a.enable(23),v.push(a.mask)}function x(v){let E=d[v.type],k;if(E){let R=Qn[E];k=cf.clone(R.uniforms)}else k=v.uniforms;return k}function T(v,E){let k=u.get(E);return k!==void 0?++k.usedTimes:(k=new $v(i,E,v,s),c.push(k),u.set(E,k)),k}function M(v){if(--v.usedTimes===0){let E=c.indexOf(v);c[E]=c[c.length-1],c.pop(),u.delete(v.cacheKey),v.destroy()}}function w(v){o.remove(v)}function S(){o.dispose()}return{getParameters:g,getProgramCacheKey:y,getUniforms:x,acquireProgram:T,releaseProgram:M,releaseShaderCache:w,programs:c,dispose:S}}function Qv(){let i=new WeakMap;function e(a){return i.has(a)}function t(a){let o=i.get(a);return o===void 0&&(o={},i.set(a,o)),o}function n(a){i.delete(a)}function s(a,o,l){i.get(a)[o]=l}function r(){i=new WeakMap}return{has:e,get:t,remove:n,update:s,dispose:r}}function ex(i,e){return i.groupOrder!==e.groupOrder?i.groupOrder-e.groupOrder:i.renderOrder!==e.renderOrder?i.renderOrder-e.renderOrder:i.material.id!==e.material.id?i.material.id-e.material.id:i.materialVariant!==e.materialVariant?i.materialVariant-e.materialVariant:i.z!==e.z?i.z-e.z:i.id-e.id}function Cf(i,e){return i.groupOrder!==e.groupOrder?i.groupOrder-e.groupOrder:i.renderOrder!==e.renderOrder?i.renderOrder-e.renderOrder:i.z!==e.z?e.z-i.z:i.id-e.id}function Pf(){let i=[],e=0,t=[],n=[],s=[];function r(){e=0,t.length=0,n.length=0,s.length=0}function a(d){let f=0;return d.isInstancedMesh&&(f+=2),d.isSkinnedMesh&&(f+=1),f}function o(d,f,g,y,m,p){let x=i[e];return x===void 0?(x={id:d.id,object:d,geometry:f,material:g,materialVariant:a(d),groupOrder:y,renderOrder:d.renderOrder,z:m,group:p},i[e]=x):(x.id=d.id,x.object=d,x.geometry=f,x.material=g,x.materialVariant=a(d),x.groupOrder=y,x.renderOrder=d.renderOrder,x.z=m,x.group=p),e++,x}function l(d,f,g,y,m,p,x){x.reversedDepth===!0&&(m=-m);let T=o(d,f,g,y,m,p);g.transmission>0?n.push(T):g.transparent===!0?s.push(T):t.push(T)}function c(d,f,g,y,m,p){let x=o(d,f,g,y,m,p);g.transmission>0?n.unshift(x):g.transparent===!0?s.unshift(x):t.unshift(x)}function u(d,f){t.length>1&&t.sort(d||ex),n.length>1&&n.sort(f||Cf),s.length>1&&s.sort(f||Cf)}function h(){for(let d=e,f=i.length;d<f;d++){let g=i[d];if(g.id===null)break;g.id=null,g.object=null,g.geometry=null,g.material=null,g.group=null}}return{opaque:t,transmissive:n,transparent:s,init:r,push:l,unshift:c,finish:h,sort:u}}function tx(){let i=new WeakMap;function e(n,s){let r=i.get(n),a;return r===void 0?(a=new Pf,i.set(n,[a])):s>=r.length?(a=new Pf,r.push(a)):a=r[s],a}function t(){i=new WeakMap}return{get:e,dispose:t}}function nx(){let i={};return{get:function(e){if(i[e.id]!==void 0)return i[e.id];let t;switch(e.type){case"SunLight":case"DirectionalLight":t={direction:new P,color:new Ze};break;case"SpotLight":t={position:new P,direction:new P,color:new Ze,distance:0,coneCos:0,penumbraCos:0,decay:0};break;case"PointLight":t={position:new P,color:new Ze,distance:0,decay:0};break;case"HemisphereLight":t={direction:new P,skyColor:new Ze,groundColor:new Ze};break;case"RectAreaLight":t={color:new Ze,position:new P,halfWidth:new P,halfHeight:new P};break}return i[e.id]=t,t}}}function ix(){let i={};return{get:function(e){if(i[e.id]!==void 0)return i[e.id];let t;switch(e.type){case"SunLight":case"DirectionalLight":t={shadowIntensity:1,shadowBias:0,shadowNormalBias:0,shadowRadius:1,shadowMapSize:new ne};break;case"SpotLight":t={shadowIntensity:1,shadowBias:0,shadowNormalBias:0,shadowRadius:1,shadowMapSize:new ne};break;case"PointLight":t={shadowIntensity:1,shadowBias:0,shadowNormalBias:0,shadowRadius:1,shadowMapSize:new ne,shadowCameraNear:1,shadowCameraFar:1e3};break}return i[e.id]=t,t}}}var sx=0;function rx(i,e){return(e.castShadow?2:0)-(i.castShadow?2:0)+(e.map?1:0)-(i.map?1:0)}function ax(i){let e=new nx,t=ix(),n={version:0,hash:{sunLength:-1,directionalLength:-1,pointLength:-1,spotLength:-1,rectAreaLength:-1,hemiLength:-1,numSunShadows:-1,numDirectionalShadows:-1,numPointShadows:-1,numSpotShadows:-1,numSpotMaps:-1},ambient:[0,0,0],sun:[],sunShadow:[],sunShadowMap:[],sunShadowMatrix:[],sunShadowCascade:[],directional:[],directionalShadow:[],directionalShadowMap:[],directionalShadowMatrix:[],spot:[],spotLightMap:[],spotShadow:[],spotShadowMap:[],spotLightMatrix:[],rectArea:[],rectAreaLTC1:null,rectAreaLTC2:null,point:[],pointShadow:[],pointShadowMap:[],pointShadowMatrix:[],hemi:[],numSpotLightShadowsWithMaps:0},s=new P,r=new gt,a=new gt;function o(c){let u=0,h=0,d=0,f=0,g=0,y=0,m=0,p=0,x=0,T=0,M=0,w=0,S=0,v=0,E=0,k=0;c.sort(rx);for(let D=0,O=c.length;D<O;D++){let I=c[D],U=I.color,F=I.intensity,X=I.distance,B=null;if(I.shadow&&I.shadow.map&&(I.shadow.map.texture.format===Ui?B=I.shadow.map.texture:B=I.shadow.map.depthTexture||I.shadow.map.texture),I.isAmbientLight)u+=U.r*F,h+=U.g*F,d+=U.b*F;else if(I.isSunLight){let j=e.get(I);if(j.color.copy(I.color).multiplyScalar(I.intensity),I.castShadow){let W=I.shadow,ee=t.get(I);ee.shadowIntensity=W.intensity,ee.shadowBias=W.bias,ee.shadowNormalBias=W.normalBias,ee.shadowRadius=W.radius,ee.shadowMapSize.copy(W.mapSize).multiply(W.getFrameExtents()),n.sunShadow[g]=ee,n.sunShadowMap[g]=B;let oe=W.getViewportCount();for(let Ee=0;Ee<oe;Ee++)n.sunShadowMatrix[y+Ee]=W.getMatrix(Ee),n.sunShadowCascade[y+Ee]=W._cascadeData[Ee];y+=oe,g++}n.sun[f]=j,f++}else if(I.isDirectionalLight){let j=e.get(I);if(j.color.copy(I.color).multiplyScalar(I.intensity),I.castShadow){let W=I.shadow,ee=t.get(I);ee.shadowIntensity=W.intensity,ee.shadowBias=W.bias,ee.shadowNormalBias=W.normalBias,ee.shadowRadius=W.radius,ee.shadowMapSize=W.mapSize,n.directionalShadow[m]=ee,n.directionalShadowMap[m]=B,n.directionalShadowMatrix[m]=I.shadow.matrix,w++}n.directional[m]=j,m++}else if(I.isSpotLight){let j=e.get(I);j.position.setFromMatrixPosition(I.matrixWorld),j.color.copy(U).multiplyScalar(F),j.distance=X,j.coneCos=Math.cos(I.angle),j.penumbraCos=Math.cos(I.angle*(1-I.penumbra)),j.decay=I.decay,n.spot[x]=j;let W=I.shadow;if(I.map&&(n.spotLightMap[E]=I.map,E++,W.updateMatrices(I),I.castShadow&&k++),n.spotLightMatrix[x]=W.matrix,I.castShadow){let ee=t.get(I);ee.shadowIntensity=W.intensity,ee.shadowBias=W.bias,ee.shadowNormalBias=W.normalBias,ee.shadowRadius=W.radius,ee.shadowMapSize=W.mapSize,n.spotShadow[x]=ee,n.spotShadowMap[x]=B,v++}x++}else if(I.isRectAreaLight){let j=e.get(I);j.color.copy(U).multiplyScalar(F),j.halfWidth.set(I.width*.5,0,0),j.halfHeight.set(0,I.height*.5,0),n.rectArea[T]=j,T++}else if(I.isPointLight){let j=e.get(I);if(j.color.copy(I.color).multiplyScalar(I.intensity),j.distance=I.distance,j.decay=I.decay,I.castShadow){let W=I.shadow,ee=t.get(I);ee.shadowIntensity=W.intensity,ee.shadowBias=W.bias,ee.shadowNormalBias=W.normalBias,ee.shadowRadius=W.radius,ee.shadowMapSize=W.mapSize,ee.shadowCameraNear=W.camera.near,ee.shadowCameraFar=W.camera.far,n.pointShadow[p]=ee,n.pointShadowMap[p]=B,n.pointShadowMatrix[p]=I.shadow.matrix,S++}n.point[p]=j,p++}else if(I.isHemisphereLight){let j=e.get(I);j.skyColor.copy(I.color).multiplyScalar(F),j.groundColor.copy(I.groundColor).multiplyScalar(F),n.hemi[M]=j,M++}}T>0&&(i.has("OES_texture_float_linear")===!0?(n.rectAreaLTC1=Me.LTC_FLOAT_1,n.rectAreaLTC2=Me.LTC_FLOAT_2):(n.rectAreaLTC1=Me.LTC_HALF_1,n.rectAreaLTC2=Me.LTC_HALF_2)),n.ambient[0]=u,n.ambient[1]=h,n.ambient[2]=d;let R=n.hash;(R.sunLength!==f||R.directionalLength!==m||R.pointLength!==p||R.spotLength!==x||R.rectAreaLength!==T||R.hemiLength!==M||R.numSunShadows!==g||R.numDirectionalShadows!==w||R.numPointShadows!==S||R.numSpotShadows!==v||R.numSpotMaps!==E)&&(n.sun.length=f,n.directional.length=m,n.spot.length=x,n.rectArea.length=T,n.point.length=p,n.hemi.length=M,n.sunShadow.length=g,n.sunShadowMap.length=g,n.sunShadowMatrix.length=y,n.sunShadowCascade.length=y,n.directionalShadow.length=w,n.directionalShadowMap.length=w,n.directionalShadowMatrix.length=w,n.pointShadow.length=S,n.pointShadowMap.length=S,n.pointShadowMatrix.length=S,n.spotShadow.length=v,n.spotShadowMap.length=v,n.spotLightMatrix.length=v+E-k,n.spotLightMap.length=E,n.numSpotLightShadowsWithMaps=k,R.sunLength=f,R.directionalLength=m,R.pointLength=p,R.spotLength=x,R.rectAreaLength=T,R.hemiLength=M,R.numSunShadows=g,R.numDirectionalShadows=w,R.numPointShadows=S,R.numSpotShadows=v,R.numSpotMaps=E,n.version=sx++)}function l(c,u){let h=0,d=0,f=0,g=0,y=0,m=0,p=u.matrixWorldInverse;for(let x=0,T=c.length;x<T;x++){let M=c[x];if(M.isSunLight){let w=n.sun[h];w.direction.setFromMatrixPosition(M.matrixWorld),w.direction.transformDirection(p),h++}else if(M.isDirectionalLight){let w=n.directional[d];w.direction.setFromMatrixPosition(M.matrixWorld),s.setFromMatrixPosition(M.target.matrixWorld),w.direction.sub(s),w.direction.transformDirection(p),d++}else if(M.isSpotLight){let w=n.spot[g];w.position.setFromMatrixPosition(M.matrixWorld),w.position.applyMatrix4(p),w.direction.setFromMatrixPosition(M.matrixWorld),s.setFromMatrixPosition(M.target.matrixWorld),w.direction.sub(s),w.direction.transformDirection(p),g++}else if(M.isRectAreaLight){let w=n.rectArea[y];w.position.setFromMatrixPosition(M.matrixWorld),w.position.applyMatrix4(p),a.identity(),r.copy(M.matrixWorld),r.premultiply(p),a.extractRotation(r),w.halfWidth.set(M.width*.5,0,0),w.halfHeight.set(0,M.height*.5,0),w.halfWidth.applyMatrix4(a),w.halfHeight.applyMatrix4(a),y++}else if(M.isPointLight){let w=n.point[f];w.position.setFromMatrixPosition(M.matrixWorld),w.position.applyMatrix4(p),f++}else if(M.isHemisphereLight){let w=n.hemi[m];w.direction.setFromMatrixPosition(M.matrixWorld),w.direction.transformDirection(p),m++}}}return{setup:o,setupView:l,state:n}}function If(i){let e=new ax(i),t=[],n=[],s=[];function r(h){u.camera=h,t.length=0,n.length=0,s.length=0}function a(h){h.isLightProbeGrid?s.push(h):t.push(h)}function o(h){n.push(h)}function l(){e.setup(t),s.sort((h,d)=>h.priority-d.priority||h.id-d.id)}function c(h){e.setupView(t,h)}let u={lightsArray:t,shadowsArray:n,lightProbeGridArray:s,camera:null,lights:e,transmissionRenderTarget:{},textureUnits:0};return{init:r,state:u,setupLights:l,setupLightsView:c,pushLight:a,pushShadow:o}}function ox(i){let e=new WeakMap;function t(s,r=0){let a=e.get(s),o;return a===void 0?(o=new If(i),e.set(s,[o])):r>=a.length?(o=new If(i),a.push(o)):o=a[r],o}function n(){e=new WeakMap}return{get:t,dispose:n}}var lx=`void main() {
	gl_Position = vec4( position, 1.0 );
}`,cx=`uniform sampler2D shadow_pass;
uniform vec2 resolution;
uniform float radius;
void main() {
	const float samples = float( VSM_SAMPLES );
	float mean = 0.0;
	float squared_mean = 0.0;
	float uvStride = samples <= 1.0 ? 0.0 : 2.0 / ( samples - 1.0 );
	float uvStart = samples <= 1.0 ? 0.0 : - 1.0;
	for ( float i = 0.0; i < samples; i ++ ) {
		float uvOffset = uvStart + i * uvStride;
		#ifdef HORIZONTAL_PASS
			vec2 distribution = textureLod( shadow_pass, ( gl_FragCoord.xy + vec2( uvOffset, 0.0 ) * radius ) / resolution, 0.0 ).rg;
			mean += distribution.x;
			squared_mean += distribution.y * distribution.y + distribution.x * distribution.x;
		#else
			float depth = textureLod( shadow_pass, ( gl_FragCoord.xy + vec2( 0.0, uvOffset ) * radius ) / resolution, 0.0 ).r;
			mean += depth;
			squared_mean += depth * depth;
		#endif
	}
	mean = mean / samples;
	squared_mean = squared_mean / samples;
	float std_dev = sqrt( max( 0.0, squared_mean - mean * mean ) );
	gl_FragColor = vec4( mean, std_dev, 0.0, 1.0 );
}`,ux=[new P(1,0,0),new P(-1,0,0),new P(0,1,0),new P(0,-1,0),new P(0,0,1),new P(0,0,-1)],hx=[new P(0,-1,0),new P(0,-1,0),new P(0,0,1),new P(0,0,-1),new P(0,-1,0),new P(0,-1,0)],kf=new gt,pa=new P,Hu=new P;function dx(i,e,t){let n=new Ci,s=new ne,r=new ne,a=new xt,o=new Go,l=new Vo,c={},u=t.maxTextureSize,h={[Ni]:sn,[sn]:Ni,[rn]:rn},d=new $n({defines:{VSM_SAMPLES:8},uniforms:{shadow_pass:{value:null},resolution:{value:new ne},radius:{value:4}},vertexShader:lx,fragmentShader:cx}),f=d.clone();f.defines.HORIZONTAL_PASS=1;let g=new Nt;g.setAttribute("position",new kn(new Float32Array([-1,-1,.5,3,-1,.5,-1,3,.5]),3));let y=new ft(g,d),m=this;this.enabled=!1,this.autoUpdate=!0,this.needsUpdate=!1,this.type=is;let p=this.type;this.render=function(S,v,E){if(m.enabled===!1||m.autoUpdate===!1&&m.needsUpdate===!1||S.length===0)return;this.type===_d&&(Ge("WebGLShadowMap: PCFSoftShadowMap has been removed. Using PCFShadowMap instead."),this.type=is);let k=i.getRenderTarget(),R=i.getActiveCubeFace(),D=i.getActiveMipmapLevel(),O=i.state;O.setBlending(ss),O.buffers.depth.getReversed()===!0?O.buffers.color.setClear(0,0,0,0):O.buffers.color.setClear(1,1,1,1),O.buffers.depth.setTest(!0),O.setScissorTest(!1);let I=p!==this.type;I&&v.traverse(function(U){U.material&&(Array.isArray(U.material)?U.material.forEach(F=>F.needsUpdate=!0):U.material.needsUpdate=!0)});for(let U=0,F=S.length;U<F;U++){let X=S[U],B=X.shadow;if(B===void 0){Ge("WebGLShadowMap:",X,"has no shadow.");continue}if(B.autoUpdate===!1&&B.needsUpdate===!1)continue;s.copy(B.mapSize);let j=B.getFrameExtents();s.multiply(j),r.copy(B.mapSize),(s.x>u||s.y>u)&&(s.x>u&&(r.x=Math.floor(u/j.x),s.x=r.x*j.x,B.mapSize.x=r.x),s.y>u&&(r.y=Math.floor(u/j.y),s.y=r.y*j.y,B.mapSize.y=r.y));let W=i.state.buffers.depth.getReversed();if(B.camera._reversedDepth=W,B.map===null||I===!0){if(B.map!==null&&(B.map.depthTexture!==null&&(B.map.depthTexture.dispose(),B.map.depthTexture=null),B.map.dispose()),this.type===qs){if(X.isPointLight){Ge("WebGLShadowMap: VSM shadow maps are not supported for PointLights. Use PCF or BasicShadowMap instead.");continue}B.map=new pn(s.x,s.y,{format:Ui,type:Nn,minFilter:en,magFilter:en,generateMipmaps:!1}),B.map.texture.name=X.name+".shadowMap",B.map.depthTexture=new hi(s.x,s.y,bn),B.map.depthTexture.name=X.name+".shadowMapDepth",B.map.depthTexture.format=Wn,B.map.depthTexture.compareFunction=null,B.map.depthTexture.minFilter=wt,B.map.depthTexture.magFilter=wt}else X.isPointLight?(B.map=new ga(s.x),B.map.depthTexture=new zr(s.x,Ln)):(B.map=new pn(s.x,s.y),B.map.depthTexture=new hi(s.x,s.y,Ln)),B.map.depthTexture.name=X.name+".shadowMap",B.map.depthTexture.format=Wn,this.type===is?(B.map.depthTexture.compareFunction=W?wu:Tu,B.map.depthTexture.minFilter=en,B.map.depthTexture.magFilter=en):(B.map.depthTexture.compareFunction=null,B.map.depthTexture.minFilter=wt,B.map.depthTexture.magFilter=wt);B.camera.updateProjectionMatrix()}B.map.isWebGLCubeRenderTarget!==!0&&(B.map.width!==s.x||B.map.height!==s.y)&&B.map.setSize(s.x,s.y);let ee=B.map.isWebGLCubeRenderTarget?6:B.getViewportCount();X.isPointLight!==!0&&B.updateMatrices(X,E);let oe=(B.camera.layers.mask&4294967294)!==0?B.camera.layers:E.layers;for(let Ee=0;Ee<ee;Ee++){let Ke=B.getCamera(Ee);if(X.isPointLight){let Y=B.camera,ve=B.matrix,we=X.distance||Y.far;we!==Y.far&&(Y.far=we,Y.updateProjectionMatrix()),pa.setFromMatrixPosition(X.matrixWorld),Y.position.copy(pa),Hu.copy(Y.position),Hu.add(ux[Ee]),Y.up.copy(hx[Ee]),Y.lookAt(Hu),Y.updateMatrixWorld(),ve.makeTranslation(-pa.x,-pa.y,-pa.z),kf.multiplyMatrices(Y.projectionMatrix,Y.matrixWorldInverse),B._frustum.setFromProjectionMatrix(kf,Y.coordinateSystem,Y.reversedDepth)}if(B.map.isWebGLCubeRenderTarget)i.setRenderTarget(B.map,Ee),i.clear();else{Ee===0&&(i.setRenderTarget(B.map),i.clear());let Y=B.getViewport(Ee);a.set(r.x*Y.x,r.y*Y.y,r.x*Y.z,r.y*Y.w),O.viewport(a)}n=B.getFrustum(Ee),M(v,E,Ke,X,oe,this.type)}B.isPointLightShadow!==!0&&this.type===qs&&x(B,E),B.needsUpdate=!1}p=this.type,m.needsUpdate=!1,i.setRenderTarget(k,R,D)};function x(S,v){let E=e.update(y);d.defines.VSM_SAMPLES!==S.blurSamples&&(d.defines.VSM_SAMPLES=S.blurSamples,f.defines.VSM_SAMPLES=S.blurSamples,d.needsUpdate=!0,f.needsUpdate=!0),S.mapPass===null?S.mapPass=new pn(s.x,s.y,{format:Ui,type:Nn}):(S.mapPass.width!==S.map.width||S.mapPass.height!==S.map.height)&&S.mapPass.setSize(S.map.width,S.map.height),d.uniforms.shadow_pass.value=S.map.depthTexture,d.uniforms.resolution.value.set(S.map.width,S.map.height),d.uniforms.radius.value=S.radius,i.setRenderTarget(S.mapPass),i.clear(),i.renderBufferDirect(v,null,E,d,y,null),f.uniforms.shadow_pass.value=S.mapPass.texture,f.uniforms.resolution.value.set(S.map.width,S.map.height),f.uniforms.radius.value=S.radius,i.setRenderTarget(S.map),i.clear(),i.renderBufferDirect(v,null,E,f,y,null)}function T(S,v,E,k){let R=null,D=E.isPointLight===!0?S.customDistanceMaterial:S.customDepthMaterial;if(D!==void 0)R=D;else if(R=E.isPointLight===!0?l:o,i.localClippingEnabled&&v.clipShadows===!0&&Array.isArray(v.clippingPlanes)&&v.clippingPlanes.length!==0||v.displacementMap&&v.displacementScale!==0||v.alphaMap&&v.alphaTest>0||v.map&&v.alphaTest>0||v.alphaToCoverage===!0){let O=R.uuid,I=v.uuid,U=c[O];U===void 0&&(U={},c[O]=U);let F=U[I];F===void 0&&(F=R.clone(),U[I]=F,v.addEventListener("dispose",w)),R=F}if(R.visible=v.visible,R.wireframe=v.wireframe,k===qs?R.side=v.shadowSide!==null?v.shadowSide:v.side:R.side=v.shadowSide!==null?v.shadowSide:h[v.side],R.alphaMap=v.alphaMap,R.alphaTest=v.alphaToCoverage===!0?.5:v.alphaTest,R.map=v.map,R.clipShadows=v.clipShadows,R.clippingPlanes=v.clippingPlanes,R.clipIntersection=v.clipIntersection,R.displacementMap=v.displacementMap,R.displacementScale=v.displacementScale,R.displacementBias=v.displacementBias,R.wireframeLinewidth=v.wireframeLinewidth,R.linewidth=v.linewidth,E.isPointLight===!0&&R.isMeshDistanceMaterial===!0){let O=i.properties.get(R);O.light=E}return R}function M(S,v,E,k,R,D){if(S.visible===!1)return;if(S.layers.test(R)&&(S.isMesh||S.isLine||S.isPoints)&&(S.castShadow||S.receiveShadow&&D===qs)&&(!S.frustumCulled||S.intersectsFrustum(n))){S.modelViewMatrix.multiplyMatrices(E.matrixWorldInverse,S.matrixWorld);let U=e.update(S),F=S.material;if(Array.isArray(F)){let X=U.groups;for(let B=0,j=X.length;B<j;B++){let W=X[B],ee=F[W.materialIndex];if(ee&&ee.visible){let oe=T(S,ee,k,D);S.onBeforeShadow(i,S,v,E,U,oe,W),i.renderBufferDirect(E,null,U,oe,S,W),S.onAfterShadow(i,S,v,E,U,oe,W)}}}else if(F.visible){let X=T(S,F,k,D);S.onBeforeShadow(i,S,v,E,U,X,null),i.renderBufferDirect(E,null,U,X,S,null),S.onAfterShadow(i,S,v,E,U,X,null)}}let I=S.children;for(let U=0,F=I.length;U<F;U++)M(I[U],v,E,k,R,D)}function w(S){S.target.removeEventListener("dispose",w);for(let E in c){let k=c[E],R=S.target.uuid;R in k&&(k[R].dispose(),delete k[R])}}}function fx(i,e){function t(){let C=!1,q=new xt,se=null,ae=new xt(0,0,0,0);return{setMask:function(ye){se!==ye&&!C&&(i.colorMask(ye,ye,ye,ye),se=ye)},setLocked:function(ye){C=ye},setClear:function(ye,_e,He,re,Ye){Ye===!0&&(ye*=re,_e*=re,He*=re),q.set(ye,_e,He,re),ae.equals(q)===!1&&(i.clearColor(ye,_e,He,re),ae.copy(q))},reset:function(){C=!1,se=null,ae.set(-1,0,0,0)}}}function n(){let C=!1,q=!1,se=null,ae=null,ye=null;return{setReversed:function(_e){if(q!==_e){let He=e.get("EXT_clip_control");_e?He.clipControlEXT(He.LOWER_LEFT_EXT,He.ZERO_TO_ONE_EXT):He.clipControlEXT(He.LOWER_LEFT_EXT,He.NEGATIVE_ONE_TO_ONE_EXT),q=_e;let re=ye;ye=null,this.setClear(re)}},getReversed:function(){return q},setTest:function(_e){_e?xe(i.DEPTH_TEST):Oe(i.DEPTH_TEST)},setMask:function(_e){se!==_e&&!C&&(i.depthMask(_e),se=_e)},setFunc:function(_e){if(q&&(_e=Qd[_e]),ae!==_e){switch(_e){case _o:i.depthFunc(i.NEVER);break;case bo:i.depthFunc(i.ALWAYS);break;case Mo:i.depthFunc(i.LESS);break;case Ns:i.depthFunc(i.LEQUAL);break;case So:i.depthFunc(i.EQUAL);break;case Eo:i.depthFunc(i.GEQUAL);break;case To:i.depthFunc(i.GREATER);break;case wo:i.depthFunc(i.NOTEQUAL);break;default:i.depthFunc(i.LEQUAL)}ae=_e}},setLocked:function(_e){C=_e},setClear:function(_e){ye!==_e&&(ye=_e,q&&(_e=1-_e),i.clearDepth(_e))},reset:function(){C=!1,se=null,ae=null,ye=null,q=!1}}}function s(){let C=!1,q=null,se=null,ae=null,ye=null,_e=null,He=null,re=null,Ye=null;return{setTest:function(ke){C||(ke?xe(i.STENCIL_TEST):Oe(i.STENCIL_TEST))},setMask:function(ke){q!==ke&&!C&&(i.stencilMask(ke),q=ke)},setFunc:function(ke,be,$e){(se!==ke||ae!==be||ye!==$e)&&(i.stencilFunc(ke,be,$e),se=ke,ae=be,ye=$e)},setOp:function(ke,be,$e){(_e!==ke||He!==be||re!==$e)&&(i.stencilOp(ke,be,$e),_e=ke,He=be,re=$e)},setLocked:function(ke){C=ke},setClear:function(ke){Ye!==ke&&(i.clearStencil(ke),Ye=ke)},reset:function(){C=!1,q=null,se=null,ae=null,ye=null,_e=null,He=null,re=null,Ye=null}}}let r=new t,a=new n,o=new s,l={},c=new WeakMap,u={},h={},d={},f=new WeakMap,g=[],y=null,m=!1,p=null,x=null,T=null,M=null,w=null,S=null,v=null,E=new Ze(0,0,0),k=0,R=!1,D=null,O=null,I=null,U=null,F=null,X=i.getParameter(i.MAX_COMBINED_TEXTURE_IMAGE_UNITS),B=!1,j=0,W=i.getParameter(i.VERSION);W.indexOf("WebGL")!==-1?(j=parseFloat(/^WebGL (\d)/.exec(W)[1]),B=j>=1):W.indexOf("OpenGL ES")!==-1&&(j=parseFloat(/^OpenGL ES (\d)/.exec(W)[1]),B=j>=2);let ee=null,oe={},Ee=i.getParameter(i.SCISSOR_BOX),Ke=i.getParameter(i.VIEWPORT),Y=new xt().fromArray(Ee),ve=new xt().fromArray(Ke);function we(C,q,se,ae){let ye=new Uint8Array(4),_e=i.createTexture();i.bindTexture(C,_e),i.texParameteri(C,i.TEXTURE_MIN_FILTER,i.NEAREST),i.texParameteri(C,i.TEXTURE_MAG_FILTER,i.NEAREST);for(let He=0;He<se;He++)C===i.TEXTURE_3D||C===i.TEXTURE_2D_ARRAY?i.texImage3D(q,0,i.RGBA,1,1,ae,0,i.RGBA,i.UNSIGNED_BYTE,ye):i.texImage2D(q+He,0,i.RGBA,1,1,0,i.RGBA,i.UNSIGNED_BYTE,ye);return _e}let Ue={};Ue[i.TEXTURE_2D]=we(i.TEXTURE_2D,i.TEXTURE_2D,1),Ue[i.TEXTURE_CUBE_MAP]=we(i.TEXTURE_CUBE_MAP,i.TEXTURE_CUBE_MAP_POSITIVE_X,6),Ue[i.TEXTURE_2D_ARRAY]=we(i.TEXTURE_2D_ARRAY,i.TEXTURE_2D_ARRAY,1,1),Ue[i.TEXTURE_3D]=we(i.TEXTURE_3D,i.TEXTURE_3D,1,1),r.setClear(0,0,0,1),a.setClear(1),o.setClear(0),xe(i.DEPTH_TEST),a.setFunc(Ns),ge(!1),qe(iu),xe(i.CULL_FACE),le(ss);function xe(C){u[C]!==!0&&(i.enable(C),u[C]=!0)}function Oe(C){u[C]!==!1&&(i.disable(C),u[C]=!1)}function Mt(C,q){return C===i.FRAMEBUFFER?d[i.DRAW_FRAMEBUFFER]===q&&d[i.READ_FRAMEBUFFER]===q?!1:(i.bindFramebuffer(i.FRAMEBUFFER,q),d[i.DRAW_FRAMEBUFFER]=q,d[i.READ_FRAMEBUFFER]=q,!0):d[C]===q?!1:(i.bindFramebuffer(C,q),d[C]=q,!0)}function Be(C){return C===i.FRAMEBUFFER&&(C=i.DRAW_FRAMEBUFFER),d[C]||null}function je(C,q){let se=g,ae=!1;if(C){se=f.get(q),se===void 0&&(se=[],f.set(q,se));let ye=C.textures;if(se.length!==ye.length||se[0]!==i.COLOR_ATTACHMENT0){for(let _e=0,He=ye.length;_e<He;_e++)se[_e]=i.COLOR_ATTACHMENT0+_e;se.length=ye.length,ae=!0}}else se[0]!==i.BACK&&(se[0]=i.BACK,ae=!0);ae&&i.drawBuffers(se)}function ot(C){return y!==C?(i.useProgram(C),y=C,!0):!1}let te={[rs]:i.FUNC_ADD,[Md]:i.FUNC_SUBTRACT,[Sd]:i.FUNC_REVERSE_SUBTRACT};te[Ed]=i.MIN,te[Td]=i.MAX;let he={[wd]:i.ZERO,[Ad]:i.ONE,[Rd]:i.SRC_COLOR,[ou]:i.SRC_ALPHA,[Nd]:i.SRC_ALPHA_SATURATE,[kd]:i.DST_COLOR,[Pd]:i.DST_ALPHA,[Cd]:i.ONE_MINUS_SRC_COLOR,[lu]:i.ONE_MINUS_SRC_ALPHA,[Ld]:i.ONE_MINUS_DST_COLOR,[Id]:i.ONE_MINUS_DST_ALPHA,[Dd]:i.CONSTANT_COLOR,[Ud]:i.ONE_MINUS_CONSTANT_COLOR,[Od]:i.CONSTANT_ALPHA,[Fd]:i.ONE_MINUS_CONSTANT_ALPHA};function le(C,q,se,ae,ye,_e,He,re,Ye,ke){if(C===ss){m===!0&&(Oe(i.BLEND),m=!1);return}if(m===!1&&(xe(i.BLEND),m=!0),C!==bd){if(C!==p||ke!==R){if((x!==rs||w!==rs)&&(i.blendEquation(i.FUNC_ADD),x=rs,w=rs),ke)switch(C){case Ys:i.blendFuncSeparate(i.ONE,i.ONE_MINUS_SRC_ALPHA,i.ONE,i.ONE_MINUS_SRC_ALPHA);break;case su:i.blendFunc(i.ONE,i.ONE);break;case ru:i.blendFuncSeparate(i.ZERO,i.ONE_MINUS_SRC_COLOR,i.ZERO,i.ONE);break;case au:i.blendFuncSeparate(i.DST_COLOR,i.ONE_MINUS_SRC_ALPHA,i.ZERO,i.ONE);break;default:Fe("WebGLState: Invalid blending: ",C);break}else switch(C){case Ys:i.blendFuncSeparate(i.SRC_ALPHA,i.ONE_MINUS_SRC_ALPHA,i.ONE,i.ONE_MINUS_SRC_ALPHA);break;case su:i.blendFuncSeparate(i.SRC_ALPHA,i.ONE,i.ONE,i.ONE);break;case ru:Fe("WebGLState: SubtractiveBlending requires material.premultipliedAlpha = true");break;case au:Fe("WebGLState: MultiplyBlending requires material.premultipliedAlpha = true");break;default:Fe("WebGLState: Invalid blending: ",C);break}T=null,M=null,S=null,v=null,E.set(0,0,0),k=0,p=C,R=ke}return}ye=ye||q,_e=_e||se,He=He||ae,(q!==x||ye!==w)&&(i.blendEquationSeparate(te[q],te[ye]),x=q,w=ye),(se!==T||ae!==M||_e!==S||He!==v)&&(i.blendFuncSeparate(he[se],he[ae],he[_e],he[He]),T=se,M=ae,S=_e,v=He),(re.equals(E)===!1||Ye!==k)&&(i.blendColor(re.r,re.g,re.b,Ye),E.copy(re),k=Ye),p=C,R=!1}function Te(C,q){C.side===rn?Oe(i.CULL_FACE):xe(i.CULL_FACE);let se=C.side===sn;q&&(se=!se),ge(se),C.blending===Ys&&C.transparent===!1?le(ss):le(C.blending,C.blendEquation,C.blendSrc,C.blendDst,C.blendEquationAlpha,C.blendSrcAlpha,C.blendDstAlpha,C.blendColor,C.blendAlpha,C.premultipliedAlpha),a.setFunc(C.depthFunc),a.setTest(C.depthTest),a.setMask(C.depthWrite),r.setMask(C.colorWrite);let ae=C.stencilWrite;o.setTest(ae),ae&&(o.setMask(C.stencilWriteMask),o.setFunc(C.stencilFunc,C.stencilRef,C.stencilFuncMask),o.setOp(C.stencilFail,C.stencilZFail,C.stencilZPass)),tt(C.polygonOffset,C.polygonOffsetFactor,C.polygonOffsetUnits),C.alphaToCoverage===!0?xe(i.SAMPLE_ALPHA_TO_COVERAGE):Oe(i.SAMPLE_ALPHA_TO_COVERAGE)}function ge(C){D!==C&&(C?i.frontFace(i.CW):i.frontFace(i.CCW),D=C)}function qe(C){C!==vd?(xe(i.CULL_FACE),C!==O&&(C===iu?i.cullFace(i.BACK):C===xd?i.cullFace(i.FRONT):i.cullFace(i.FRONT_AND_BACK))):Oe(i.CULL_FACE),O=C}function Ne(C){C!==I&&(B&&i.lineWidth(C),I=C)}function tt(C,q,se){C?(xe(i.POLYGON_OFFSET_FILL),(U!==q||F!==se)&&(U=q,F=se,a.getReversed()&&(q=-q,se=-se),i.polygonOffset(q,se))):Oe(i.POLYGON_OFFSET_FILL)}function st(C){C?xe(i.SCISSOR_TEST):Oe(i.SCISSOR_TEST)}function ct(C){C===void 0&&(C=i.TEXTURE0+X-1),ee!==C&&(i.activeTexture(C),ee=C)}function N(C,q,se){se===void 0&&(ee===null?se=i.TEXTURE0+X-1:se=ee);let ae=oe[se];ae===void 0&&(ae={type:void 0,texture:void 0},oe[se]=ae),(ae.type!==C||ae.texture!==q)&&(ee!==se&&(i.activeTexture(se),ee=se),i.bindTexture(C,q||Ue[C]),ae.type=C,ae.texture=q)}function It(){let C=oe[ee];C!==void 0&&C.type!==void 0&&(i.bindTexture(C.type,null),C.type=void 0,C.texture=void 0)}function nt(){try{i.compressedTexImage2D(...arguments)}catch(C){Fe("WebGLState:",C)}}function pt(){try{i.compressedTexImage3D(...arguments)}catch(C){Fe("WebGLState:",C)}}function ce(){try{i.texSubImage2D(...arguments)}catch(C){Fe("WebGLState:",C)}}function At(){try{i.texSubImage3D(...arguments)}catch(C){Fe("WebGLState:",C)}}function ze(){try{i.compressedTexSubImage2D(...arguments)}catch(C){Fe("WebGLState:",C)}}function We(){try{i.compressedTexSubImage3D(...arguments)}catch(C){Fe("WebGLState:",C)}}function A(){try{i.texStorage2D(...arguments)}catch(C){Fe("WebGLState:",C)}}function _(){try{i.texStorage3D(...arguments)}catch(C){Fe("WebGLState:",C)}}function z(){try{i.texImage2D(...arguments)}catch(C){Fe("WebGLState:",C)}}function ie(){try{i.texImage3D(...arguments)}catch(C){Fe("WebGLState:",C)}}function Q(C){return h[C]!==void 0?h[C]:i.getParameter(C)}function ue(C,q){h[C]!==q&&(i.pixelStorei(C,q),h[C]=q)}function fe(C){Y.equals(C)===!1&&(i.scissor(C.x,C.y,C.z,C.w),Y.copy(C))}function $(C){ve.equals(C)===!1&&(i.viewport(C.x,C.y,C.z,C.w),ve.copy(C))}function Z(C,q){let se=c.get(q);se===void 0&&(se=new WeakMap,c.set(q,se));let ae=se.get(C);ae===void 0&&(ae=i.getUniformBlockIndex(q,C.name),i.uniformBlockBinding(q,ae,ae),se.set(C,ae))}function de(C,q,se){let ye=c.get(q).get(C);l[ye]!==se&&(i.bindBufferBase(i.UNIFORM_BUFFER,ye,se),l[ye]=se)}function Re(){i.disable(i.BLEND),i.disable(i.CULL_FACE),i.disable(i.DEPTH_TEST),i.disable(i.POLYGON_OFFSET_FILL),i.disable(i.SCISSOR_TEST),i.disable(i.STENCIL_TEST),i.disable(i.SAMPLE_ALPHA_TO_COVERAGE),i.blendEquation(i.FUNC_ADD),i.blendFunc(i.ONE,i.ZERO),i.blendFuncSeparate(i.ONE,i.ZERO,i.ONE,i.ZERO),i.blendColor(0,0,0,0),i.colorMask(!0,!0,!0,!0),i.clearColor(0,0,0,0),i.depthMask(!0),i.depthFunc(i.LESS),a.setReversed(!1),i.clearDepth(1),i.stencilMask(4294967295),i.stencilFunc(i.ALWAYS,0,4294967295),i.stencilOp(i.KEEP,i.KEEP,i.KEEP),i.clearStencil(0),i.cullFace(i.BACK),i.frontFace(i.CCW),i.polygonOffset(0,0),i.activeTexture(i.TEXTURE0),i.bindFramebuffer(i.FRAMEBUFFER,null),i.bindFramebuffer(i.DRAW_FRAMEBUFFER,null),i.bindFramebuffer(i.READ_FRAMEBUFFER,null),i.useProgram(null),i.lineWidth(1),i.scissor(0,0,i.canvas.width,i.canvas.height),i.viewport(0,0,i.canvas.width,i.canvas.height),i.pixelStorei(i.PACK_ALIGNMENT,4),i.pixelStorei(i.UNPACK_ALIGNMENT,4),i.pixelStorei(i.UNPACK_FLIP_Y_WEBGL,!1),i.pixelStorei(i.UNPACK_PREMULTIPLY_ALPHA_WEBGL,!1),i.pixelStorei(i.UNPACK_COLORSPACE_CONVERSION_WEBGL,i.BROWSER_DEFAULT_WEBGL),i.pixelStorei(i.PACK_ROW_LENGTH,0),i.pixelStorei(i.PACK_SKIP_PIXELS,0),i.pixelStorei(i.PACK_SKIP_ROWS,0),i.pixelStorei(i.UNPACK_ROW_LENGTH,0),i.pixelStorei(i.UNPACK_IMAGE_HEIGHT,0),i.pixelStorei(i.UNPACK_SKIP_PIXELS,0),i.pixelStorei(i.UNPACK_SKIP_ROWS,0),i.pixelStorei(i.UNPACK_SKIP_IMAGES,0),u={},h={},ee=null,oe={},d={},l={},f=new WeakMap,g=[],y=null,m=!1,p=null,x=null,T=null,M=null,w=null,S=null,v=null,E=new Ze(0,0,0),k=0,R=!1,D=null,O=null,I=null,U=null,F=null,Y.set(0,0,i.canvas.width,i.canvas.height),ve.set(0,0,i.canvas.width,i.canvas.height),r.reset(),a.reset(),o.reset()}return{buffers:{color:r,depth:a,stencil:o},enable:xe,disable:Oe,bindFramebuffer:Mt,getBoundFramebuffer:Be,drawBuffers:je,useProgram:ot,setBlending:le,setMaterial:Te,setFlipSided:ge,setCullFace:qe,setLineWidth:Ne,setPolygonOffset:tt,setScissorTest:st,activeTexture:ct,bindTexture:N,unbindTexture:It,compressedTexImage2D:nt,compressedTexImage3D:pt,texImage2D:z,texImage3D:ie,pixelStorei:ue,getParameter:Q,updateUBOMapping:Z,uniformBlockBinding:de,texStorage2D:A,texStorage3D:_,texSubImage2D:ce,texSubImage3D:At,compressedTexSubImage2D:ze,compressedTexSubImage3D:We,scissor:fe,viewport:$,reset:Re}}function px(i,e,t,n,s,r,a){let o=e.has("WEBGL_multisampled_render_to_texture")?e.get("WEBGL_multisampled_render_to_texture"):null,l=typeof navigator>"u"?!1:/OculusBrowser/g.test(navigator.userAgent),c=new ne,u=new WeakMap,h=new Set,d,f=new WeakMap,g=new Set,y=new FinalizationRegistry(A=>g.delete(A)),m=!1;try{m=typeof OffscreenCanvas<"u"&&new OffscreenCanvas(1,1).getContext("2d")!==null}catch{}function p(A,_){return m?new OffscreenCanvas(A,_):Pr("canvas")}function x(A,_,z){let ie=1,Q=We(A);if((Q.width>z||Q.height>z)&&(ie=z/Math.max(Q.width,Q.height)),ie<1)if(typeof HTMLImageElement<"u"&&A instanceof HTMLImageElement||typeof HTMLCanvasElement<"u"&&A instanceof HTMLCanvasElement||typeof ImageBitmap<"u"&&A instanceof ImageBitmap||typeof VideoFrame<"u"&&A instanceof VideoFrame){let ue=Math.floor(ie*Q.width),fe=Math.floor(ie*Q.height);d===void 0&&(d=p(ue,fe));let $=_?p(ue,fe):d;return $.width=ue,$.height=fe,$.getContext("2d").drawImage(A,0,0,ue,fe),Ge("WebGLRenderer: Texture has been resized from ("+Q.width+"x"+Q.height+") to ("+ue+"x"+fe+")."),$}else return"data"in A&&Ge("WebGLRenderer: Image in DataTexture is too big ("+Q.width+"x"+Q.height+")."),A;return A}function T(A){return A.type===bn&&(e.has("OES_texture_float_linear")===!1||e.has("EXT_color_buffer_float")===!1)?!1:A.generateMipmaps}function M(A){i.generateMipmap(A)}function w(A){return A.isWebGLCubeRenderTarget?i.TEXTURE_CUBE_MAP:A.isWebGL3DRenderTarget?i.TEXTURE_3D:A.isWebGLArrayRenderTarget||A.isCompressedArrayTexture?i.TEXTURE_2D_ARRAY:i.TEXTURE_2D}function S(A,_,z,ie,Q,ue=!1){if(A!==null){if(i[A]!==void 0)return i[A];Ge("WebGLRenderer: Attempt to use non-existing WebGL internal format '"+A+"'")}let fe;ie&&(fe=e.get("EXT_texture_norm16"),fe||Ge("WebGLRenderer: Unable to use normalized textures without EXT_texture_norm16 extension"));let $=_;if(_===i.RED&&(z===i.FLOAT&&($=i.R32F),z===i.HALF_FLOAT&&($=i.R16F),z===i.UNSIGNED_BYTE&&($=i.R8),z===i.UNSIGNED_SHORT&&fe&&($=fe.R16_EXT),z===i.SHORT&&fe&&($=fe.R16_SNORM_EXT)),_===i.RED_INTEGER&&(z===i.UNSIGNED_BYTE&&($=i.R8UI),z===i.UNSIGNED_SHORT&&($=i.R16UI),z===i.UNSIGNED_INT&&($=i.R32UI),z===i.BYTE&&($=i.R8I),z===i.SHORT&&($=i.R16I),z===i.INT&&($=i.R32I)),_===i.RG&&(z===i.FLOAT&&($=i.RG32F),z===i.HALF_FLOAT&&($=i.RG16F),z===i.UNSIGNED_BYTE&&($=i.RG8),z===i.UNSIGNED_SHORT&&fe&&($=fe.RG16_EXT),z===i.SHORT&&fe&&($=fe.RG16_SNORM_EXT)),_===i.RG_INTEGER&&(z===i.UNSIGNED_BYTE&&($=i.RG8UI),z===i.UNSIGNED_SHORT&&($=i.RG16UI),z===i.UNSIGNED_INT&&($=i.RG32UI),z===i.BYTE&&($=i.RG8I),z===i.SHORT&&($=i.RG16I),z===i.INT&&($=i.RG32I)),_===i.RGB_INTEGER&&(z===i.UNSIGNED_BYTE&&($=i.RGB8UI),z===i.UNSIGNED_SHORT&&($=i.RGB16UI),z===i.UNSIGNED_INT&&($=i.RGB32UI),z===i.BYTE&&($=i.RGB8I),z===i.SHORT&&($=i.RGB16I),z===i.INT&&($=i.RGB32I)),_===i.RGBA_INTEGER&&(z===i.UNSIGNED_BYTE&&($=i.RGBA8UI),z===i.UNSIGNED_SHORT&&($=i.RGBA16UI),z===i.UNSIGNED_INT&&($=i.RGBA32UI),z===i.BYTE&&($=i.RGBA8I),z===i.SHORT&&($=i.RGBA16I),z===i.INT&&($=i.RGBA32I)),_===i.RGB&&(z===i.UNSIGNED_SHORT&&fe&&($=fe.RGB16_EXT),z===i.SHORT&&fe&&($=fe.RGB16_SNORM_EXT),z===i.UNSIGNED_INT_5_9_9_9_REV&&($=i.RGB9_E5),z===i.UNSIGNED_INT_10F_11F_11F_REV&&($=i.R11F_G11F_B10F)),_===i.RGBA){let Z=ue?Cr:at.getTransfer(Q);z===i.FLOAT&&($=i.RGBA32F),z===i.HALF_FLOAT&&($=i.RGBA16F),z===i.UNSIGNED_BYTE&&($=Z===ht?i.SRGB8_ALPHA8:i.RGBA8),z===i.UNSIGNED_SHORT&&fe&&($=fe.RGBA16_EXT),z===i.SHORT&&fe&&($=fe.RGBA16_SNORM_EXT),z===i.UNSIGNED_SHORT_4_4_4_4&&($=i.RGBA4),z===i.UNSIGNED_SHORT_5_5_5_1&&($=i.RGB5_A1)}return($===i.R16F||$===i.R32F||$===i.RG16F||$===i.RG32F||$===i.RGBA16F||$===i.RGBA32F)&&e.get("EXT_color_buffer_float"),$}function v(A,_){let z;return A?_===null||_===Ln||_===ls?z=i.DEPTH24_STENCIL8:_===bn?z=i.DEPTH32F_STENCIL8:_===$s&&(z=i.DEPTH24_STENCIL8,Ge("DepthTexture: 16 bit depth attachment is not supported with stencil. Using 24-bit attachment.")):_===null||_===Ln||_===ls?z=i.DEPTH_COMPONENT24:_===bn?z=i.DEPTH_COMPONENT32F:_===$s&&(z=i.DEPTH_COMPONENT16),z}function E(A,_){return T(A)===!0||A.isFramebufferTexture&&A.minFilter!==wt&&A.minFilter!==en?Math.log2(Math.max(_.width,_.height))+1:A.mipmaps.length>0?A.mipmaps.length:A.isCompressedTexture&&Array.isArray(A.image)?_.mipmaps.length:1}function k(A){let _=new WeakRef(A);n.get(A).__ref=_,g.add(_),y.register(A,_,_)}function R(A){let _=n.get(A).__ref;_!==void 0&&(g.delete(_),y.unregister(_))}function D(A){I(A.target)}function O(A){U(A.target)}function I(A){A.removeEventListener("dispose",D),R(A),X(A),A.isVideoTexture&&u.delete(A),A.isHTMLTexture&&h.delete(A)}function U(A){A.removeEventListener("dispose",O),R(A),j(A)}function F(){for(let A of g){let _=A.deref();_!==void 0&&(_.isRenderTarget===!0?U(_):I(_))}g.clear(),h.clear()}function X(A){let _=n.get(A);if(_.__webglInit===void 0)return;let z=A.source,ie=f.get(z);if(ie){let Q=ie[_.__cacheKey];Q.usedTimes--,Q.usedTimes===0&&B(A),Object.keys(ie).length===0&&f.delete(z)}n.remove(A)}function B(A){let _=n.get(A);i.deleteTexture(_.__webglTexture);let z=A.source,ie=f.get(z);delete ie[_.__cacheKey],a.memory.textures--}function j(A){let _=n.get(A);_.__depthDisposeCallback&&_.__depthDisposeCallback();let z=A.depthTexture;if(z&&z.renderTarget===A&&I(z),A.isWebGLCubeRenderTarget)for(let Q=0;Q<6;Q++){if(Array.isArray(_.__webglFramebuffer[Q]))for(let ue=0;ue<_.__webglFramebuffer[Q].length;ue++)i.deleteFramebuffer(_.__webglFramebuffer[Q][ue]);else i.deleteFramebuffer(_.__webglFramebuffer[Q]);_.__webglDepthbuffer&&i.deleteRenderbuffer(_.__webglDepthbuffer[Q])}else{if(Array.isArray(_.__webglFramebuffer))for(let Q=0;Q<_.__webglFramebuffer.length;Q++)i.deleteFramebuffer(_.__webglFramebuffer[Q]);else i.deleteFramebuffer(_.__webglFramebuffer);if(_.__webglDepthbuffer&&i.deleteRenderbuffer(_.__webglDepthbuffer),_.__webglMultisampledFramebuffer&&i.deleteFramebuffer(_.__webglMultisampledFramebuffer),_.__webglColorRenderbuffer)for(let Q=0;Q<_.__webglColorRenderbuffer.length;Q++)_.__webglColorRenderbuffer[Q]&&i.deleteRenderbuffer(_.__webglColorRenderbuffer[Q]);_.__webglDepthRenderbuffer&&i.deleteRenderbuffer(_.__webglDepthRenderbuffer)}let ie=A.textures;for(let Q=0,ue=ie.length;Q<ue;Q++){let fe=n.get(ie[Q]);fe.__webglTexture&&(i.deleteTexture(fe.__webglTexture),a.memory.textures--),n.remove(ie[Q])}n.remove(A)}let W=0;function ee(){W=0}function oe(){return W}function Ee(A){W=A}function Ke(){let A=W;return A>=s.maxTextures&&Ge("WebGLTextures: Trying to use "+(A+1)+" texture units while this GPU supports only "+s.maxTextures),W+=1,A}function Y(A){let _=[];return _.push(A.wrapS),_.push(A.wrapT),_.push(A.wrapR||0),_.push(A.magFilter),_.push(A.minFilter),_.push(A.anisotropy),_.push(A.internalFormat),_.push(A.format),_.push(A.type),_.push(A.generateMipmaps),_.push(A.mipmapsAutoUpdate),_.push(A.premultiplyAlpha),_.push(A.flipY),_.push(A.unpackAlignment),_.push(A.colorSpace),_.join()}function ve(A,_){let z=n.get(A);if(A.isVideoTexture&&At(A),A.isRenderTargetTexture===!1&&A.isExternalTexture!==!0&&A.version>0&&z.__version!==A.version){let ie=A.image;if(ie===null)Ge("WebGLRenderer: Texture marked for update but no image data found.");else if(ie.complete===!1)Ge("WebGLRenderer: Texture marked for update but image is incomplete");else{le(z,A,_);return}}else A.isExternalTexture&&(z.__webglTexture=A.sourceTexture?A.sourceTexture:null);t.bindTexture(i.TEXTURE_2D,z.__webglTexture,i.TEXTURE0+_)}function we(A,_){let z=n.get(A);if(A.isRenderTargetTexture===!1&&A.version>0&&z.__version!==A.version){le(z,A,_);return}else A.isExternalTexture&&(z.__webglTexture=A.sourceTexture?A.sourceTexture:null);t.bindTexture(i.TEXTURE_2D_ARRAY,z.__webglTexture,i.TEXTURE0+_)}function Ue(A,_){let z=n.get(A);if(A.isRenderTargetTexture===!1&&A.version>0&&z.__version!==A.version){le(z,A,_);return}t.bindTexture(i.TEXTURE_3D,z.__webglTexture,i.TEXTURE0+_)}function xe(A,_){let z=n.get(A);if(A.version>0&&z.__version!==A.version){Te(z,A,_);return}t.bindTexture(i.TEXTURE_CUBE_MAP,z.__webglTexture,i.TEXTURE0+_)}let Oe={[Ds]:i.REPEAT,[Hn]:i.CLAMP_TO_EDGE,[Ao]:i.MIRRORED_REPEAT},Mt={[wt]:i.NEAREST,[il]:i.NEAREST_MIPMAP_NEAREST,[yu]:i.NEAREST_MIPMAP_LINEAR,[en]:i.LINEAR,[Hd]:i.LINEAR_MIPMAP_NEAREST,[os]:i.LINEAR_MIPMAP_LINEAR},Be={[Xd]:i.NEVER,[Au]:i.ALWAYS,[Kd]:i.LESS,[Tu]:i.LEQUAL,[qd]:i.EQUAL,[wu]:i.GEQUAL,[Yd]:i.GREATER,[$d]:i.NOTEQUAL};function je(A,_){let z=_.magFilter,ie=_.minFilter;if(_.type===bn&&_.format!==Wn&&_.format!==Jn&&e.has("OES_texture_float_linear")===!1&&((z!==wt||ie!==wt&&ie!==il)&&Gn("WebGLRenderer: Unable to use linear filtering with floating point textures. OES_texture_float_linear not supported on this device. Falling back to nearest filtering."),z=wt,ie=ie!==wt&&ie!==en&&_.mipmaps.length>0?il:wt),i.texParameteri(A,i.TEXTURE_WRAP_S,Oe[_.wrapS]),i.texParameteri(A,i.TEXTURE_WRAP_T,Oe[_.wrapT]),(A===i.TEXTURE_3D||A===i.TEXTURE_2D_ARRAY)&&i.texParameteri(A,i.TEXTURE_WRAP_R,Oe[_.wrapR]),i.texParameteri(A,i.TEXTURE_MAG_FILTER,Mt[z]),i.texParameteri(A,i.TEXTURE_MIN_FILTER,Mt[ie]),_.compareFunction&&(i.texParameteri(A,i.TEXTURE_COMPARE_MODE,i.COMPARE_REF_TO_TEXTURE),i.texParameteri(A,i.TEXTURE_COMPARE_FUNC,Be[_.compareFunction])),e.has("EXT_texture_filter_anisotropic")===!0){if(_.magFilter===wt||_.minFilter!==yu&&_.minFilter!==os||_.type===bn&&e.has("OES_texture_float_linear")===!1)return;if(_.anisotropy>1||n.get(_).__currentAnisotropy){let Q=e.get("EXT_texture_filter_anisotropic");i.texParameterf(A,Q.TEXTURE_MAX_ANISOTROPY_EXT,Math.min(_.anisotropy,s.getMaxAnisotropy())),n.get(_).__currentAnisotropy=_.anisotropy}}}function ot(A,_){let z=!1;A.__webglInit===void 0&&(A.__webglInit=!0,_.addEventListener("dispose",D),k(_));let ie=_.source,Q=f.get(ie);Q===void 0&&(Q={},f.set(ie,Q));let ue=Y(_);if(ue!==A.__cacheKey){Q[ue]===void 0&&(Q[ue]={texture:i.createTexture(),usedTimes:0},a.memory.textures++,z=!0),Q[ue].usedTimes++;let fe=Q[A.__cacheKey];fe!==void 0&&(Q[A.__cacheKey].usedTimes--,fe.usedTimes===0&&B(_)),A.__cacheKey=ue,A.__webglTexture=Q[ue].texture}return z}function te(A,_,z){return Math.floor(Math.floor(A/z)/_)}function he(A,_,z,ie){let ue=A.updateRanges;if(ue.length===0)t.texSubImage2D(i.TEXTURE_2D,0,0,0,_.width,_.height,z,ie,_.data);else{ue.sort((Re,C)=>Re.start-C.start);let fe=0;for(let Re=1;Re<ue.length;Re++){let C=ue[fe],q=ue[Re],se=C.start+C.count,ae=te(q.start,_.width,4),ye=te(C.start,_.width,4);q.start<=se+1&&ae===ye&&te(q.start+q.count-1,_.width,4)===ae?C.count=Math.max(C.count,q.start+q.count-C.start):(++fe,ue[fe]=q)}ue.length=fe+1;let $=t.getParameter(i.UNPACK_ROW_LENGTH),Z=t.getParameter(i.UNPACK_SKIP_PIXELS),de=t.getParameter(i.UNPACK_SKIP_ROWS);t.pixelStorei(i.UNPACK_ROW_LENGTH,_.width);for(let Re=0,C=ue.length;Re<C;Re++){let q=ue[Re],se=Math.floor(q.start/4),ae=Math.ceil(q.count/4),ye=se%_.width,_e=Math.floor(se/_.width),He=ae,re=1;t.pixelStorei(i.UNPACK_SKIP_PIXELS,ye),t.pixelStorei(i.UNPACK_SKIP_ROWS,_e),t.texSubImage2D(i.TEXTURE_2D,0,ye,_e,He,re,z,ie,_.data)}A.clearUpdateRanges(),t.pixelStorei(i.UNPACK_ROW_LENGTH,$),t.pixelStorei(i.UNPACK_SKIP_PIXELS,Z),t.pixelStorei(i.UNPACK_SKIP_ROWS,de)}}function le(A,_,z){let ie=i.TEXTURE_2D;(_.isDataArrayTexture||_.isCompressedArrayTexture)&&(ie=i.TEXTURE_2D_ARRAY),_.isData3DTexture&&(ie=i.TEXTURE_3D);let Q=ot(A,_),ue=_.source;t.bindTexture(ie,A.__webglTexture,i.TEXTURE0+z);let fe=n.get(ue);if(ue.version!==fe.__version||Q===!0){if(t.activeTexture(i.TEXTURE0+z),(typeof ImageBitmap<"u"&&_.image instanceof ImageBitmap)===!1){let re=at.getPrimaries(at.workingColorSpace),Ye=_.colorSpace===mi?null:at.getPrimaries(_.colorSpace),ke=_.colorSpace===mi||re===Ye?i.NONE:i.BROWSER_DEFAULT_WEBGL;t.pixelStorei(i.UNPACK_FLIP_Y_WEBGL,_.flipY),t.pixelStorei(i.UNPACK_PREMULTIPLY_ALPHA_WEBGL,_.premultiplyAlpha),t.pixelStorei(i.UNPACK_COLORSPACE_CONVERSION_WEBGL,ke)}t.pixelStorei(i.UNPACK_ALIGNMENT,_.unpackAlignment);let Z=x(_.image,!1,s.maxTextureSize);Z=ze(_,Z);let de=r.convert(_.format,_.colorSpace),Re=r.convert(_.type),C=S(_.internalFormat,de,Re,_.normalized,_.colorSpace,_.isVideoTexture);je(ie,_);let q,se=_.mipmaps,ae=_.isVideoTexture!==!0,ye=fe.__version===void 0||Q===!0,_e=ue.dataReady,He=E(_,Z);if(_.isDepthTexture)C=v(_.format===Jn,_.type),ye&&(ae?t.texStorage2D(i.TEXTURE_2D,1,C,Z.width,Z.height):t.texImage2D(i.TEXTURE_2D,0,C,Z.width,Z.height,0,de,Re,null));else if(_.isDataTexture)if(se.length>0){ae&&ye&&t.texStorage2D(i.TEXTURE_2D,He,C,se[0].width,se[0].height);for(let re=0,Ye=se.length;re<Ye;re++)q=se[re],ae?_e&&t.texSubImage2D(i.TEXTURE_2D,re,0,0,q.width,q.height,de,Re,q.data):t.texImage2D(i.TEXTURE_2D,re,C,q.width,q.height,0,de,Re,q.data);_.generateMipmaps=!1}else ae?(ye&&t.texStorage2D(i.TEXTURE_2D,He,C,Z.width,Z.height),_e&&he(_,Z,de,Re)):t.texImage2D(i.TEXTURE_2D,0,C,Z.width,Z.height,0,de,Re,Z.data);else if(_.isCompressedTexture)if(_.isCompressedArrayTexture){ae&&ye&&t.texStorage3D(i.TEXTURE_2D_ARRAY,He,C,se[0].width,se[0].height,Z.depth);for(let re=0,Ye=se.length;re<Ye;re++)if(q=se[re],_.format!==Dn)if(de!==null)if(ae){if(_e)if(_.layerUpdates.size>0){let ke=Nu(q.width,q.height,_.format,_.type);for(let be of _.layerUpdates){let $e=q.data.subarray(be*ke/q.data.BYTES_PER_ELEMENT,(be+1)*ke/q.data.BYTES_PER_ELEMENT);t.compressedTexSubImage3D(i.TEXTURE_2D_ARRAY,re,0,0,be,q.width,q.height,1,de,$e)}}else t.compressedTexSubImage3D(i.TEXTURE_2D_ARRAY,re,0,0,0,q.width,q.height,Z.depth,de,q.data)}else t.compressedTexImage3D(i.TEXTURE_2D_ARRAY,re,C,q.width,q.height,Z.depth,0,q.data,0,0);else Ge("WebGLRenderer: Attempt to load unsupported compressed texture format in .uploadTexture()");else ae?_e&&t.texSubImage3D(i.TEXTURE_2D_ARRAY,re,0,0,0,q.width,q.height,Z.depth,de,Re,q.data):t.texImage3D(i.TEXTURE_2D_ARRAY,re,C,q.width,q.height,Z.depth,0,de,Re,q.data);_.layerUpdates.size>0&&_.clearLayerUpdates()}else{ae&&ye&&t.texStorage2D(i.TEXTURE_2D,He,C,se[0].width,se[0].height);for(let re=0,Ye=se.length;re<Ye;re++)q=se[re],_.format!==Dn?de!==null?ae?_e&&t.compressedTexSubImage2D(i.TEXTURE_2D,re,0,0,q.width,q.height,de,q.data):t.compressedTexImage2D(i.TEXTURE_2D,re,C,q.width,q.height,0,q.data):Ge("WebGLRenderer: Attempt to load unsupported compressed texture format in .uploadTexture()"):ae?_e&&t.texSubImage2D(i.TEXTURE_2D,re,0,0,q.width,q.height,de,Re,q.data):t.texImage2D(i.TEXTURE_2D,re,C,q.width,q.height,0,de,Re,q.data)}else if(_.isDataArrayTexture)if(ae){if(ye&&t.texStorage3D(i.TEXTURE_2D_ARRAY,He,C,Z.width,Z.height,Z.depth),_e)if(_.layerUpdates.size>0){let re=Nu(Z.width,Z.height,_.format,_.type);for(let Ye of _.layerUpdates){let ke=Z.data.subarray(Ye*re/Z.data.BYTES_PER_ELEMENT,(Ye+1)*re/Z.data.BYTES_PER_ELEMENT);t.texSubImage3D(i.TEXTURE_2D_ARRAY,0,0,0,Ye,Z.width,Z.height,1,de,Re,ke)}_.clearLayerUpdates()}else t.texSubImage3D(i.TEXTURE_2D_ARRAY,0,0,0,0,Z.width,Z.height,Z.depth,de,Re,Z.data)}else t.texImage3D(i.TEXTURE_2D_ARRAY,0,C,Z.width,Z.height,Z.depth,0,de,Re,Z.data);else if(_.isData3DTexture)ae?(ye&&t.texStorage3D(i.TEXTURE_3D,He,C,Z.width,Z.height,Z.depth),_e&&t.texSubImage3D(i.TEXTURE_3D,0,0,0,0,Z.width,Z.height,Z.depth,de,Re,Z.data)):t.texImage3D(i.TEXTURE_3D,0,C,Z.width,Z.height,Z.depth,0,de,Re,Z.data);else if(_.isFramebufferTexture){if(ye)if(ae)t.texStorage2D(i.TEXTURE_2D,He,C,Z.width,Z.height);else{let re=Z.width,Ye=Z.height;for(let ke=0;ke<He;ke++)t.texImage2D(i.TEXTURE_2D,ke,C,re,Ye,0,de,Re,null),re>>=1,Ye>>=1}}else if(_.isHTMLTexture){if(typeof i.texElementSubImage2D=="function"){let re=i.canvas;if(re.getAttribute("content")!=="drawable"&&re.setAttribute("content","drawable"),Z.hasAttribute("drawable")||Z.setAttribute("drawable",""),Z.parentNode!==re){re.appendChild(Z),h.add(_),re.onpaint=$e=>{let kt=$e.changedElements;for(let wn of h)kt.includes(wn.image)&&(wn.needsUpdate=!0)},re.requestPaint();return}let Ye;try{Ye=re.getElementImageDefaultSize(Z)}catch($e){if($e.name!=="InvalidStateError")throw $e;re.requestPaint();return}let ke=Math.ceil(Ye.width),be=Math.ceil(Ye.height);if(ke===0||be===0)return;(ye||A.__width!==ke||A.__height!==be)&&(t.texImage2D(i.TEXTURE_2D,0,i.RGBA8,ke,be,0,i.RGBA,i.UNSIGNED_BYTE,null),A.__width=ke,A.__height=be),i.texElementSubImage2D(i.TEXTURE_2D,0,0,0,Z,{width:ke,height:be}),i.texParameteri(i.TEXTURE_2D,i.TEXTURE_MIN_FILTER,i.LINEAR),i.texParameteri(i.TEXTURE_2D,i.TEXTURE_WRAP_S,i.CLAMP_TO_EDGE),i.texParameteri(i.TEXTURE_2D,i.TEXTURE_WRAP_T,i.CLAMP_TO_EDGE)}}else if(se.length>0){if(ae&&ye){let re=We(se[0]);t.texStorage2D(i.TEXTURE_2D,He,C,re.width,re.height)}for(let re=0,Ye=se.length;re<Ye;re++)q=se[re],ae?_e&&t.texSubImage2D(i.TEXTURE_2D,re,0,0,de,Re,q):t.texImage2D(i.TEXTURE_2D,re,C,de,Re,q);_.generateMipmaps=!1}else if(ae){if(ye){let re=We(Z);t.texStorage2D(i.TEXTURE_2D,He,C,re.width,re.height)}_e&&t.texSubImage2D(i.TEXTURE_2D,0,0,0,de,Re,Z)}else t.texImage2D(i.TEXTURE_2D,0,C,de,Re,Z);T(_)&&_.mipmapsAutoUpdate===!0&&M(ie),fe.__version=ue.version,_.onUpdate&&_.onUpdate(_)}A.__version=_.version}function Te(A,_,z){if(_.image.length!==6)return;let ie=ot(A,_),Q=_.source;t.bindTexture(i.TEXTURE_CUBE_MAP,A.__webglTexture,i.TEXTURE0+z);let ue=n.get(Q);if(Q.version!==ue.__version||ie===!0){t.activeTexture(i.TEXTURE0+z);let fe=at.getPrimaries(at.workingColorSpace),$=_.colorSpace===mi?null:at.getPrimaries(_.colorSpace),Z=_.colorSpace===mi||fe===$?i.NONE:i.BROWSER_DEFAULT_WEBGL;t.pixelStorei(i.UNPACK_FLIP_Y_WEBGL,_.flipY),t.pixelStorei(i.UNPACK_PREMULTIPLY_ALPHA_WEBGL,_.premultiplyAlpha),t.pixelStorei(i.UNPACK_ALIGNMENT,_.unpackAlignment),t.pixelStorei(i.UNPACK_COLORSPACE_CONVERSION_WEBGL,Z);let de=_.isCompressedTexture||_.image[0].isCompressedTexture,Re=_.image[0]&&_.image[0].isDataTexture,C=[];for(let be=0;be<6;be++)!de&&!Re?C[be]=x(_.image[be],!0,s.maxCubemapSize):C[be]=Re?_.image[be].image:_.image[be],C[be]=ze(_,C[be]);let q=C[0],se=r.convert(_.format,_.colorSpace),ae=r.convert(_.type),ye=S(_.internalFormat,se,ae,_.normalized,_.colorSpace),_e=_.isVideoTexture!==!0,He=ue.__version===void 0||ie===!0,re=Q.dataReady,Ye=E(_,q);je(i.TEXTURE_CUBE_MAP,_);let ke;if(_.isDepthTexture){if(ye=v(_.format===Jn,_.type),He)if(_e)t.texStorage2D(i.TEXTURE_CUBE_MAP,1,ye,q.width,q.height);else for(let be=0;be<6;be++)t.texImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+be,0,ye,q.width,q.height,0,se,ae,null)}else if(de){_e&&He&&t.texStorage2D(i.TEXTURE_CUBE_MAP,Ye,ye,q.width,q.height);for(let be=0;be<6;be++){ke=C[be].mipmaps;for(let $e=0;$e<ke.length;$e++){let kt=ke[$e];_.format!==Dn?se!==null?_e?re&&t.compressedTexSubImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+be,$e,0,0,kt.width,kt.height,se,kt.data):t.compressedTexImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+be,$e,ye,kt.width,kt.height,0,kt.data):Ge("WebGLRenderer: Attempt to load unsupported compressed texture format in .setTextureCube()"):_e?re&&t.texSubImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+be,$e,0,0,kt.width,kt.height,se,ae,kt.data):t.texImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+be,$e,ye,kt.width,kt.height,0,se,ae,kt.data)}}}else{if(ke=_.mipmaps,_e&&He){ke.length>0&&Ye++;let be=We(C[0]);t.texStorage2D(i.TEXTURE_CUBE_MAP,Ye,ye,be.width,be.height)}for(let be=0;be<6;be++)if(Re){_e?re&&t.texSubImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+be,0,0,0,C[be].width,C[be].height,se,ae,C[be].data):t.texImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+be,0,ye,C[be].width,C[be].height,0,se,ae,C[be].data);for(let $e=0;$e<ke.length;$e++){let wn=ke[$e].image[be].image;_e?re&&t.texSubImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+be,$e+1,0,0,wn.width,wn.height,se,ae,wn.data):t.texImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+be,$e+1,ye,wn.width,wn.height,0,se,ae,wn.data)}}else{_e?re&&t.texSubImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+be,0,0,0,se,ae,C[be]):t.texImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+be,0,ye,se,ae,C[be]);for(let $e=0;$e<ke.length;$e++){let kt=ke[$e];_e?re&&t.texSubImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+be,$e+1,0,0,se,ae,kt.image[be]):t.texImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+be,$e+1,ye,se,ae,kt.image[be])}}}T(_)&&_.mipmapsAutoUpdate===!0&&M(i.TEXTURE_CUBE_MAP),ue.__version=Q.version,_.onUpdate&&_.onUpdate(_)}A.__version=_.version}function ge(A,_,z,ie,Q,ue){let fe=r.convert(z.format,z.colorSpace),$=r.convert(z.type),Z=S(z.internalFormat,fe,$,z.normalized,z.colorSpace),de=n.get(_),Re=n.get(z);if(Re.__renderTarget=_,!de.__hasExternalTextures){let C=Math.max(1,_.width>>ue),q=Math.max(1,_.height>>ue);Q===i.TEXTURE_3D||Q===i.TEXTURE_2D_ARRAY?t.texImage3D(Q,ue,Z,C,q,_.depth,0,fe,$,null):t.texImage2D(Q,ue,Z,C,q,0,fe,$,null)}t.bindFramebuffer(i.FRAMEBUFFER,A),ce(_)?o.framebufferTexture2DMultisampleEXT(i.FRAMEBUFFER,ie,Q,Re.__webglTexture,0,pt(_)):(Q===i.TEXTURE_2D||Q>=i.TEXTURE_CUBE_MAP_POSITIVE_X&&Q<=i.TEXTURE_CUBE_MAP_NEGATIVE_Z)&&i.framebufferTexture2D(i.FRAMEBUFFER,ie,Q,Re.__webglTexture,ue),t.bindFramebuffer(i.FRAMEBUFFER,null)}function qe(A,_,z){if(i.bindRenderbuffer(i.RENDERBUFFER,A),_.depthBuffer){let ie=_.depthTexture,Q=ie&&ie.isDepthTexture?ie.type:null,ue=v(_.stencilBuffer,Q),fe=_.stencilBuffer?i.DEPTH_STENCIL_ATTACHMENT:i.DEPTH_ATTACHMENT;ce(_)?o.renderbufferStorageMultisampleEXT(i.RENDERBUFFER,pt(_),ue,_.width,_.height):z?i.renderbufferStorageMultisample(i.RENDERBUFFER,pt(_),ue,_.width,_.height):i.renderbufferStorage(i.RENDERBUFFER,ue,_.width,_.height),i.framebufferRenderbuffer(i.FRAMEBUFFER,fe,i.RENDERBUFFER,A)}else{let ie=_.textures;for(let Q=0;Q<ie.length;Q++){let ue=ie[Q],fe=r.convert(ue.format,ue.colorSpace),$=r.convert(ue.type),Z=S(ue.internalFormat,fe,$,ue.normalized,ue.colorSpace);ce(_)?o.renderbufferStorageMultisampleEXT(i.RENDERBUFFER,pt(_),Z,_.width,_.height):z?i.renderbufferStorageMultisample(i.RENDERBUFFER,pt(_),Z,_.width,_.height):i.renderbufferStorage(i.RENDERBUFFER,Z,_.width,_.height)}}i.bindRenderbuffer(i.RENDERBUFFER,null)}function Ne(A,_,z){let ie=_.isWebGLCubeRenderTarget===!0;if(t.bindFramebuffer(i.FRAMEBUFFER,A),!(_.depthTexture&&_.depthTexture.isDepthTexture))throw new Error("THREE.WebGLTextures: renderTarget.depthTexture must be an instance of THREE.DepthTexture.");let Q=n.get(_.depthTexture);Q.__renderTarget=_;let ue=ie?_.depthTexture.image[0]:_.depthTexture.image;(!Q.__webglTexture||ue.width!==_.width||ue.height!==_.height)&&(ue.width=_.width,ue.height=_.height,_.depthTexture.needsUpdate=!0),ie?xe(_.depthTexture,0):ve(_.depthTexture,0);let fe=Q.__webglTexture,$=pt(_),Z=ie?i.TEXTURE_CUBE_MAP_POSITIVE_X+z:i.TEXTURE_2D,de=_.depthTexture.format===Jn?i.DEPTH_STENCIL_ATTACHMENT:i.DEPTH_ATTACHMENT;if(_.depthTexture.format===Wn)ce(_)?o.framebufferTexture2DMultisampleEXT(i.FRAMEBUFFER,de,Z,fe,0,$):i.framebufferTexture2D(i.FRAMEBUFFER,de,Z,fe,0);else if(_.depthTexture.format===Jn)ce(_)?o.framebufferTexture2DMultisampleEXT(i.FRAMEBUFFER,de,Z,fe,0,$):i.framebufferTexture2D(i.FRAMEBUFFER,de,Z,fe,0);else throw new Error("THREE.WebGLTextures: Unknown depthTexture format.")}function tt(A){let _=n.get(A),z=A.isWebGLCubeRenderTarget===!0;if(_.__boundDepthTexture!==A.depthTexture){let ie=A.depthTexture;if(_.__depthDisposeCallback&&_.__depthDisposeCallback(),ie){let Q=()=>{delete _.__boundDepthTexture,delete _.__depthDisposeCallback,ie.removeEventListener("dispose",Q)};ie.addEventListener("dispose",Q),_.__depthDisposeCallback=Q}_.__boundDepthTexture=ie}if(A.depthTexture&&!_.__autoAllocateDepthBuffer)if(z)for(let ie=0;ie<6;ie++)Ne(_.__webglFramebuffer[ie],A,ie);else A.texture.mipmaps.length>0?Ne(_.__webglFramebuffer[0],A,0):Ne(_.__webglFramebuffer,A,0);else if(z){_.__webglDepthbuffer=[];for(let ie=0;ie<6;ie++)if(t.bindFramebuffer(i.FRAMEBUFFER,_.__webglFramebuffer[ie]),_.__webglDepthbuffer[ie]===void 0)_.__webglDepthbuffer[ie]=i.createRenderbuffer(),qe(_.__webglDepthbuffer[ie],A,!1);else{let Q=A.stencilBuffer?i.DEPTH_STENCIL_ATTACHMENT:i.DEPTH_ATTACHMENT,ue=_.__webglDepthbuffer[ie];i.bindRenderbuffer(i.RENDERBUFFER,ue),i.framebufferRenderbuffer(i.FRAMEBUFFER,Q,i.RENDERBUFFER,ue)}}else if(A.texture.mipmaps.length>0?t.bindFramebuffer(i.FRAMEBUFFER,_.__webglFramebuffer[0]):t.bindFramebuffer(i.FRAMEBUFFER,_.__webglFramebuffer),_.__webglDepthbuffer===void 0)_.__webglDepthbuffer=i.createRenderbuffer(),qe(_.__webglDepthbuffer,A,!1);else{let Q=A.stencilBuffer?i.DEPTH_STENCIL_ATTACHMENT:i.DEPTH_ATTACHMENT,ue=_.__webglDepthbuffer;i.bindRenderbuffer(i.RENDERBUFFER,ue),i.framebufferRenderbuffer(i.FRAMEBUFFER,Q,i.RENDERBUFFER,ue)}t.bindFramebuffer(i.FRAMEBUFFER,null)}function st(A,_,z){let ie=n.get(A);_!==void 0&&ge(ie.__webglFramebuffer,A,A.texture,i.COLOR_ATTACHMENT0,i.TEXTURE_2D,0),z!==void 0&&tt(A)}function ct(A){let _=A.texture,z=n.get(A),ie=n.get(_);A.addEventListener("dispose",O),k(A);let Q=A.textures,ue=A.isWebGLCubeRenderTarget===!0,fe=Q.length>1;if(fe||(ie.__webglTexture===void 0&&(ie.__webglTexture=i.createTexture()),ie.__version=_.version,a.memory.textures++),ue){z.__webglFramebuffer=[];for(let $=0;$<6;$++)if(_.mipmaps.length>0){z.__webglFramebuffer[$]=[];for(let Z=0;Z<_.mipmaps.length;Z++)z.__webglFramebuffer[$][Z]=i.createFramebuffer()}else z.__webglFramebuffer[$]=i.createFramebuffer()}else{if(_.mipmaps.length>0){z.__webglFramebuffer=[];for(let $=0;$<_.mipmaps.length;$++)z.__webglFramebuffer[$]=i.createFramebuffer()}else z.__webglFramebuffer=i.createFramebuffer();if(fe)for(let $=0,Z=Q.length;$<Z;$++){let de=n.get(Q[$]);de.__webglTexture===void 0&&(de.__webglTexture=i.createTexture(),a.memory.textures++)}if(A.samples>0&&ce(A)===!1){z.__webglMultisampledFramebuffer=i.createFramebuffer(),z.__webglColorRenderbuffer=[],t.bindFramebuffer(i.FRAMEBUFFER,z.__webglMultisampledFramebuffer);for(let $=0;$<Q.length;$++){let Z=Q[$];z.__webglColorRenderbuffer[$]=i.createRenderbuffer(),i.bindRenderbuffer(i.RENDERBUFFER,z.__webglColorRenderbuffer[$]);let de=r.convert(Z.format,Z.colorSpace),Re=r.convert(Z.type),C=S(Z.internalFormat,de,Re,Z.normalized,Z.colorSpace,A.isXRRenderTarget===!0),q=pt(A);i.renderbufferStorageMultisample(i.RENDERBUFFER,q,C,A.width,A.height),i.framebufferRenderbuffer(i.FRAMEBUFFER,i.COLOR_ATTACHMENT0+$,i.RENDERBUFFER,z.__webglColorRenderbuffer[$])}i.bindRenderbuffer(i.RENDERBUFFER,null),A.depthBuffer&&(z.__webglDepthRenderbuffer=i.createRenderbuffer(),qe(z.__webglDepthRenderbuffer,A,!0)),t.bindFramebuffer(i.FRAMEBUFFER,null)}}if(ue){t.bindTexture(i.TEXTURE_CUBE_MAP,ie.__webglTexture),je(i.TEXTURE_CUBE_MAP,_);for(let $=0;$<6;$++)if(_.mipmaps.length>0)for(let Z=0;Z<_.mipmaps.length;Z++)ge(z.__webglFramebuffer[$][Z],A,_,i.COLOR_ATTACHMENT0,i.TEXTURE_CUBE_MAP_POSITIVE_X+$,Z);else ge(z.__webglFramebuffer[$],A,_,i.COLOR_ATTACHMENT0,i.TEXTURE_CUBE_MAP_POSITIVE_X+$,0);T(_)?M(i.TEXTURE_CUBE_MAP):_.mipmaps.length>0&&i.texParameteri(i.TEXTURE_CUBE_MAP,i.TEXTURE_MAX_LEVEL,_.mipmaps.length-1),t.unbindTexture()}else if(fe){for(let $=0,Z=Q.length;$<Z;$++){let de=Q[$],Re=n.get(de),C=i.TEXTURE_2D;(A.isWebGL3DRenderTarget||A.isWebGLArrayRenderTarget)&&(C=A.isWebGL3DRenderTarget?i.TEXTURE_3D:i.TEXTURE_2D_ARRAY),t.bindTexture(C,Re.__webglTexture),je(C,de),ge(z.__webglFramebuffer,A,de,i.COLOR_ATTACHMENT0+$,C,0),T(de)&&M(C)}t.unbindTexture()}else{let $=i.TEXTURE_2D;if((A.isWebGL3DRenderTarget||A.isWebGLArrayRenderTarget)&&($=A.isWebGL3DRenderTarget?i.TEXTURE_3D:i.TEXTURE_2D_ARRAY),t.bindTexture($,ie.__webglTexture),je($,_),_.mipmaps.length>0)for(let Z=0;Z<_.mipmaps.length;Z++)ge(z.__webglFramebuffer[Z],A,_,i.COLOR_ATTACHMENT0,$,Z);else ge(z.__webglFramebuffer,A,_,i.COLOR_ATTACHMENT0,$,0);T(_)?M($):_.mipmaps.length>0&&i.texParameteri($,i.TEXTURE_MAX_LEVEL,_.mipmaps.length-1),t.unbindTexture()}A.depthBuffer&&tt(A)}function N(A){let _=A.textures;for(let z=0,ie=_.length;z<ie;z++){let Q=_[z];if(T(Q)&&Q.mipmapsAutoUpdate===!0){let ue=w(A),fe=n.get(Q).__webglTexture;t.bindTexture(ue,fe),M(ue),t.unbindTexture()}}}let It=[];function nt(A){if(A.samples>0){if(ce(A)===!1){let _=A.textures,z=A.width,ie=A.height,Q=i.COLOR_BUFFER_BIT,ue=A.stencilBuffer?i.DEPTH_STENCIL_ATTACHMENT:i.DEPTH_ATTACHMENT,fe=n.get(A),$=_.length>1;if($)for(let de=0;de<_.length;de++)t.bindFramebuffer(i.FRAMEBUFFER,fe.__webglMultisampledFramebuffer),i.framebufferRenderbuffer(i.FRAMEBUFFER,i.COLOR_ATTACHMENT0+de,i.RENDERBUFFER,null),t.bindFramebuffer(i.FRAMEBUFFER,fe.__webglFramebuffer),i.framebufferTexture2D(i.DRAW_FRAMEBUFFER,i.COLOR_ATTACHMENT0+de,i.TEXTURE_2D,null,0);t.bindFramebuffer(i.READ_FRAMEBUFFER,fe.__webglMultisampledFramebuffer),A.texture.mipmaps.length>0?t.bindFramebuffer(i.DRAW_FRAMEBUFFER,fe.__webglFramebuffer[0]):t.bindFramebuffer(i.DRAW_FRAMEBUFFER,fe.__webglFramebuffer);for(let de=0;de<_.length;de++){if(A.resolveDepthBuffer&&(A.depthBuffer&&(Q|=i.DEPTH_BUFFER_BIT),A.stencilBuffer&&A.resolveStencilBuffer&&(Q|=i.STENCIL_BUFFER_BIT)),$){i.framebufferRenderbuffer(i.READ_FRAMEBUFFER,i.COLOR_ATTACHMENT0,i.RENDERBUFFER,fe.__webglColorRenderbuffer[de]);let Re=n.get(_[de]).__webglTexture;i.framebufferTexture2D(i.DRAW_FRAMEBUFFER,i.COLOR_ATTACHMENT0,i.TEXTURE_2D,Re,0)}i.blitFramebuffer(0,0,z,ie,0,0,z,ie,Q,i.NEAREST),l===!0&&(It.length=0,It.push(i.COLOR_ATTACHMENT0+de),A.depthBuffer&&A.storeMultisampledDepthBuffer===!1&&It.push(ue),i.invalidateFramebuffer(i.READ_FRAMEBUFFER,It))}if(t.bindFramebuffer(i.READ_FRAMEBUFFER,null),t.bindFramebuffer(i.DRAW_FRAMEBUFFER,null),$)for(let de=0;de<_.length;de++){t.bindFramebuffer(i.FRAMEBUFFER,fe.__webglMultisampledFramebuffer),i.framebufferRenderbuffer(i.FRAMEBUFFER,i.COLOR_ATTACHMENT0+de,i.RENDERBUFFER,fe.__webglColorRenderbuffer[de]);let Re=n.get(_[de]).__webglTexture;t.bindFramebuffer(i.FRAMEBUFFER,fe.__webglFramebuffer),i.framebufferTexture2D(i.DRAW_FRAMEBUFFER,i.COLOR_ATTACHMENT0+de,i.TEXTURE_2D,Re,0)}t.bindFramebuffer(i.DRAW_FRAMEBUFFER,fe.__webglMultisampledFramebuffer)}else if(A.depthBuffer&&A.storeMultisampledDepthBuffer===!1&&l){let _=A.stencilBuffer?i.DEPTH_STENCIL_ATTACHMENT:i.DEPTH_ATTACHMENT;i.invalidateFramebuffer(i.DRAW_FRAMEBUFFER,[_])}}}function pt(A){return Math.min(s.maxSamples,A.samples)}function ce(A){let _=n.get(A);return A.samples>0&&e.has("WEBGL_multisampled_render_to_texture")===!0&&_.__useRenderToTexture!==!1}function At(A){let _=a.render.frame;u.get(A)!==_&&(u.set(A,_),A.update())}function ze(A,_){let z=A.colorSpace,ie=A.format,Q=A.type;return A.isCompressedTexture===!0||A.isVideoTexture===!0||z!==Rr&&z!==mi&&(at.getTransfer(z)===ht?(ie!==Dn||Q!==un)&&Ge("WebGLTextures: sRGB encoded textures have to use RGBAFormat and UnsignedByteType."):Fe("WebGLTextures: Unsupported texture color space:",z)),_}function We(A){return typeof HTMLImageElement<"u"&&A instanceof HTMLImageElement?(c.width=A.naturalWidth||A.width,c.height=A.naturalHeight||A.height):typeof VideoFrame<"u"&&A instanceof VideoFrame?(c.width=A.displayWidth,c.height=A.displayHeight):(c.width=A.width,c.height=A.height),c}this.allocateTextureUnit=Ke,this.resetTextureUnits=ee,this.getTextureUnits=oe,this.setTextureUnits=Ee,this.setTexture2D=ve,this.setTexture2DArray=we,this.setTexture3D=Ue,this.setTextureCube=xe,this.rebindTextures=st,this.setupRenderTarget=ct,this.updateRenderTargetMipmap=N,this.updateMultisampleRenderTarget=nt,this.setupDepthRenderbuffer=tt,this.setupFrameBufferTexture=ge,this.useMultisampledRTT=ce,this.dispose=F}function mx(i,e){function t(n,s=mi){let r,a=at.getTransfer(s);if(n===un)return i.UNSIGNED_BYTE;if(n===rl)return i.UNSIGNED_SHORT_4_4_4_4;if(n===al)return i.UNSIGNED_SHORT_5_5_5_1;if(n===_u)return i.UNSIGNED_INT_5_9_9_9_REV;if(n===bu)return i.UNSIGNED_INT_10F_11F_11F_REV;if(n===vu)return i.BYTE;if(n===xu)return i.SHORT;if(n===$s)return i.UNSIGNED_SHORT;if(n===sl)return i.INT;if(n===Ln)return i.UNSIGNED_INT;if(n===bn)return i.FLOAT;if(n===Nn)return i.HALF_FLOAT;if(n===Mu)return i.ALPHA;if(n===Su)return i.RGB;if(n===Dn)return i.RGBA;if(n===Wn)return i.DEPTH_COMPONENT;if(n===Jn)return i.DEPTH_STENCIL;if(n===Eu)return i.RED;if(n===ol)return i.RED_INTEGER;if(n===Ui)return i.RG;if(n===ll)return i.RG_INTEGER;if(n===cl)return i.RGBA_INTEGER;if(n===oa||n===la||n===ca||n===ua)if(a===ht)if(r=e.get("WEBGL_compressed_texture_s3tc_srgb"),r!==null){if(n===oa)return r.COMPRESSED_SRGB_S3TC_DXT1_EXT;if(n===la)return r.COMPRESSED_SRGB_ALPHA_S3TC_DXT1_EXT;if(n===ca)return r.COMPRESSED_SRGB_ALPHA_S3TC_DXT3_EXT;if(n===ua)return r.COMPRESSED_SRGB_ALPHA_S3TC_DXT5_EXT}else return null;else if(r=e.get("WEBGL_compressed_texture_s3tc"),r!==null){if(n===oa)return r.COMPRESSED_RGB_S3TC_DXT1_EXT;if(n===la)return r.COMPRESSED_RGBA_S3TC_DXT1_EXT;if(n===ca)return r.COMPRESSED_RGBA_S3TC_DXT3_EXT;if(n===ua)return r.COMPRESSED_RGBA_S3TC_DXT5_EXT}else return null;if(n===ul||n===hl||n===dl||n===fl)if(r=e.get("WEBGL_compressed_texture_pvrtc"),r!==null){if(n===ul)return r.COMPRESSED_RGB_PVRTC_4BPPV1_IMG;if(n===hl)return r.COMPRESSED_RGB_PVRTC_2BPPV1_IMG;if(n===dl)return r.COMPRESSED_RGBA_PVRTC_4BPPV1_IMG;if(n===fl)return r.COMPRESSED_RGBA_PVRTC_2BPPV1_IMG}else return null;if(n===pl||n===ml||n===gl||n===yl||n===vl||n===ha||n===xl)if(r=e.get("WEBGL_compressed_texture_etc"),r!==null){if(n===pl||n===ml)return a===ht?r.COMPRESSED_SRGB8_ETC2:r.COMPRESSED_RGB8_ETC2;if(n===gl)return a===ht?r.COMPRESSED_SRGB8_ALPHA8_ETC2_EAC:r.COMPRESSED_RGBA8_ETC2_EAC;if(n===yl)return r.COMPRESSED_R11_EAC;if(n===vl)return r.COMPRESSED_SIGNED_R11_EAC;if(n===ha)return r.COMPRESSED_RG11_EAC;if(n===xl)return r.COMPRESSED_SIGNED_RG11_EAC}else return null;if(n===_l||n===bl||n===Ml||n===Sl||n===El||n===Tl||n===wl||n===Al||n===Rl||n===Cl||n===Pl||n===Il||n===kl||n===Ll)if(r=e.get("WEBGL_compressed_texture_astc"),r!==null){if(n===_l)return a===ht?r.COMPRESSED_SRGB8_ALPHA8_ASTC_4x4_KHR:r.COMPRESSED_RGBA_ASTC_4x4_KHR;if(n===bl)return a===ht?r.COMPRESSED_SRGB8_ALPHA8_ASTC_5x4_KHR:r.COMPRESSED_RGBA_ASTC_5x4_KHR;if(n===Ml)return a===ht?r.COMPRESSED_SRGB8_ALPHA8_ASTC_5x5_KHR:r.COMPRESSED_RGBA_ASTC_5x5_KHR;if(n===Sl)return a===ht?r.COMPRESSED_SRGB8_ALPHA8_ASTC_6x5_KHR:r.COMPRESSED_RGBA_ASTC_6x5_KHR;if(n===El)return a===ht?r.COMPRESSED_SRGB8_ALPHA8_ASTC_6x6_KHR:r.COMPRESSED_RGBA_ASTC_6x6_KHR;if(n===Tl)return a===ht?r.COMPRESSED_SRGB8_ALPHA8_ASTC_8x5_KHR:r.COMPRESSED_RGBA_ASTC_8x5_KHR;if(n===wl)return a===ht?r.COMPRESSED_SRGB8_ALPHA8_ASTC_8x6_KHR:r.COMPRESSED_RGBA_ASTC_8x6_KHR;if(n===Al)return a===ht?r.COMPRESSED_SRGB8_ALPHA8_ASTC_8x8_KHR:r.COMPRESSED_RGBA_ASTC_8x8_KHR;if(n===Rl)return a===ht?r.COMPRESSED_SRGB8_ALPHA8_ASTC_10x5_KHR:r.COMPRESSED_RGBA_ASTC_10x5_KHR;if(n===Cl)return a===ht?r.COMPRESSED_SRGB8_ALPHA8_ASTC_10x6_KHR:r.COMPRESSED_RGBA_ASTC_10x6_KHR;if(n===Pl)return a===ht?r.COMPRESSED_SRGB8_ALPHA8_ASTC_10x8_KHR:r.COMPRESSED_RGBA_ASTC_10x8_KHR;if(n===Il)return a===ht?r.COMPRESSED_SRGB8_ALPHA8_ASTC_10x10_KHR:r.COMPRESSED_RGBA_ASTC_10x10_KHR;if(n===kl)return a===ht?r.COMPRESSED_SRGB8_ALPHA8_ASTC_12x10_KHR:r.COMPRESSED_RGBA_ASTC_12x10_KHR;if(n===Ll)return a===ht?r.COMPRESSED_SRGB8_ALPHA8_ASTC_12x12_KHR:r.COMPRESSED_RGBA_ASTC_12x12_KHR}else return null;if(n===Nl||n===Dl||n===Ul)if(r=e.get("EXT_texture_compression_bptc"),r!==null){if(n===Nl)return a===ht?r.COMPRESSED_SRGB_ALPHA_BPTC_UNORM_EXT:r.COMPRESSED_RGBA_BPTC_UNORM_EXT;if(n===Dl)return r.COMPRESSED_RGB_BPTC_SIGNED_FLOAT_EXT;if(n===Ul)return r.COMPRESSED_RGB_BPTC_UNSIGNED_FLOAT_EXT}else return null;if(n===Ol||n===Fl||n===da||n===Bl)if(r=e.get("EXT_texture_compression_rgtc"),r!==null){if(n===Ol)return r.COMPRESSED_RED_RGTC1_EXT;if(n===Fl)return r.COMPRESSED_SIGNED_RED_RGTC1_EXT;if(n===da)return r.COMPRESSED_RED_GREEN_RGTC2_EXT;if(n===Bl)return r.COMPRESSED_SIGNED_RED_GREEN_RGTC2_EXT}else return null;return n===ls?i.UNSIGNED_INT_24_8:i[n]!==void 0?i[n]:null}return{convert:t}}var gx=`
void main() {

	gl_Position = vec4( position, 1.0 );

}`,yx=`
uniform sampler2DArray depthColor;
uniform float depthWidth;
uniform float depthHeight;

void main() {

	vec2 coord = vec2( gl_FragCoord.x / depthWidth, gl_FragCoord.y / depthHeight );

	if ( coord.x >= 1.0 ) {

		gl_FragDepth = texture( depthColor, vec3( coord.x - 1.0, coord.y, 1 ) ).r;

	} else {

		gl_FragDepth = texture( depthColor, vec3( coord.x, coord.y, 0 ) ).r;

	}

}`,$u=class{constructor(){this.texture=null,this.mesh=null,this.depthNear=0,this.depthFar=0}init(e,t){if(this.texture===null){let n=new Hr(e.texture);(e.depthNear!==t.depthNear||e.depthFar!==t.depthFar)&&(this.depthNear=e.depthNear,this.depthFar=e.depthFar),this.texture=n}}getMesh(e){if(this.texture!==null&&this.mesh===null){let t=e.cameras[0].viewport,n=new $n({vertexShader:gx,fragmentShader:yx,uniforms:{depthColor:{value:this.texture},depthWidth:{value:t.z},depthHeight:{value:t.w}}});this.mesh=new ft(new _n(20,20),n)}return this.mesh}reset(){this.texture=null,this.mesh=null}getDepthTexture(){return this.texture}},Zu=class extends Xn{constructor(e,t){super();let n=this,s=null,r=1,a=null,o="local-floor",l=1,c=null,u=null,h=null,d=null,f=null,g=null,y=typeof XRWebGLBinding<"u",m=new $u,p={},x=t.getContextAttributes(),T=null,M=null,w=[],S=[],v=new ne,E=null,k=null,R=new Gt;R.viewport=new xt;let D=new Gt;D.viewport=new xt;let O=[R,D],I=new el,U=null,F=null;this.cameraAutoUpdate=!0,this.enabled=!1,this.isPresenting=!1,this.getController=function(Y){let ve=w[Y];return ve===void 0&&(ve=new zs,w[Y]=ve),ve.getTargetRaySpace()},this.getControllerGrip=function(Y){let ve=w[Y];return ve===void 0&&(ve=new zs,w[Y]=ve),ve.getGripSpace()},this.getHand=function(Y){let ve=w[Y];return ve===void 0&&(ve=new zs,w[Y]=ve),ve.getHandSpace()};function X(Y){let ve=S.indexOf(Y.inputSource);if(ve===-1)return;let we=w[ve];we!==void 0&&(we.update(Y.inputSource,Y.frame,c||a),we.dispatchEvent({type:Y.type,data:Y.inputSource}))}function B(){s.removeEventListener("select",X),s.removeEventListener("selectstart",X),s.removeEventListener("selectend",X),s.removeEventListener("squeeze",X),s.removeEventListener("squeezestart",X),s.removeEventListener("squeezeend",X),s.removeEventListener("end",B),s.removeEventListener("inputsourceschange",j);for(let Y=0;Y<w.length;Y++){let ve=S[Y];ve!==null&&(S[Y]=null,w[Y].disconnect(ve))}U=null,F=null,m.reset();for(let Y in p)delete p[Y];if(e.setRenderTarget(T),f=null,d=null,h=null,s=null,M=null,Ke.stop(),n.isPresenting=!1,e.setPixelRatio(E),e.setSize(v.width,v.height,!1),k!==null){let Y=k.camera;Y.fov=k.fov,Y.zoom=k.zoom,Y.updateProjectionMatrix(),k=null}n.dispatchEvent({type:"sessionend"})}this.setFramebufferScaleFactor=function(Y){r=Y,n.isPresenting===!0&&Ge("WebXRManager: Cannot change framebuffer scale while presenting.")},this.setReferenceSpaceType=function(Y){o=Y,n.isPresenting===!0&&Ge("WebXRManager: Cannot change reference space type while presenting.")},this.getReferenceSpace=function(){return c||a},this.setReferenceSpace=function(Y){c=Y},this.getBaseLayer=function(){return d!==null?d:f},this.getBinding=function(){return h===null&&y&&(h=new XRWebGLBinding(s,t)),h},this.getFrame=function(){return g},this.getSession=function(){return s},this.setSession=async function(Y){if(s=Y,s!==null){if(T=e.getRenderTarget(),s.addEventListener("select",X),s.addEventListener("selectstart",X),s.addEventListener("selectend",X),s.addEventListener("squeeze",X),s.addEventListener("squeezestart",X),s.addEventListener("squeezeend",X),s.addEventListener("end",B),s.addEventListener("inputsourceschange",j),x.xrCompatible!==!0&&await t.makeXRCompatible(),E=e.getPixelRatio(),e.getSize(v),y&&"createProjectionLayer"in XRWebGLBinding.prototype){let we=null,Ue=null,xe=null;x.depth&&(xe=x.stencil?t.DEPTH24_STENCIL8:t.DEPTH_COMPONENT24,we=x.stencil?Jn:Wn,Ue=x.stencil?ls:Ln);let Oe={colorFormat:t.RGBA8,depthFormat:xe,scaleFactor:r};h=this.getBinding(),d=h.createProjectionLayer(Oe),s.updateRenderState({layers:[d]}),e.setPixelRatio(1),e.setSize(d.textureWidth,d.textureHeight,!1),M=new pn(d.textureWidth,d.textureHeight,{format:Dn,type:un,depthTexture:new hi(d.textureWidth,d.textureHeight,Ue,void 0,void 0,void 0,void 0,void 0,void 0,we),stencilBuffer:x.stencil,colorSpace:e.outputColorSpace,samples:x.antialias?4:0,resolveDepthBuffer:d.ignoreDepthValues===!1,resolveStencilBuffer:d.ignoreDepthValues===!1,storeMultisampledDepthBuffer:d.ignoreDepthValues===!1,storeMultisampledStencilBuffer:d.ignoreDepthValues===!1})}else{let we={antialias:x.antialias,alpha:!0,depth:x.depth,stencil:x.stencil,framebufferScaleFactor:r};f=new XRWebGLLayer(s,t,we),s.updateRenderState({baseLayer:f}),e.setPixelRatio(1),e.setSize(f.framebufferWidth,f.framebufferHeight,!1),M=new pn(f.framebufferWidth,f.framebufferHeight,{format:Dn,type:un,colorSpace:e.outputColorSpace,stencilBuffer:x.stencil,resolveDepthBuffer:f.ignoreDepthValues===!1,resolveStencilBuffer:f.ignoreDepthValues===!1,storeMultisampledDepthBuffer:f.ignoreDepthValues===!1,storeMultisampledStencilBuffer:f.ignoreDepthValues===!1})}M.isXRRenderTarget=!0,this.setFoveation(l),c=null,a=await s.requestReferenceSpace(o),Ke.setContext(s),Ke.start(),n.isPresenting=!0,n.dispatchEvent({type:"sessionstart"})}},this.getEnvironmentBlendMode=function(){if(s!==null)return s.environmentBlendMode},this.getDepthTexture=function(){return m.getDepthTexture()};function j(Y){for(let ve=0;ve<Y.removed.length;ve++){let we=Y.removed[ve],Ue=S.indexOf(we);Ue>=0&&(S[Ue]=null,w[Ue].disconnect(we))}for(let ve=0;ve<Y.added.length;ve++){let we=Y.added[ve],Ue=S.indexOf(we);if(Ue===-1){for(let Oe=0;Oe<w.length;Oe++)if(Oe>=S.length){S.push(we),Ue=Oe;break}else if(S[Oe]===null){S[Oe]=we,Ue=Oe;break}if(Ue===-1)break}let xe=w[Ue];xe&&xe.connect(we)}}function W(Y,ve){ve===null?Y.matrixWorld.copy(Y.matrix):Y.matrixWorld.multiplyMatrices(ve.matrixWorld,Y.matrix),Y.matrixWorldInverse.copy(Y.matrixWorld).invert()}this.updateCamera=function(Y){if(s===null)return;let ve=Y.near,we=Y.far;m.texture!==null&&(m.depthNear>0&&(ve=m.depthNear),m.depthFar>0&&(we=m.depthFar)),I.near=D.near=R.near=ve,I.far=D.far=R.far=we,(U!==I.near||F!==I.far)&&(s.updateRenderState({depthNear:I.near,depthFar:I.far}),U=I.near,F=I.far),I.layers.mask=Y.layers.mask|6,R.layers.mask=I.layers.mask&-5,D.layers.mask=I.layers.mask&-3;let Ue=Y.parent,xe=I.cameras;W(I,Ue);for(let Oe=0;Oe<xe.length;Oe++)W(xe[Oe],Ue);I.projectionMatrix.copy(R.projectionMatrix),I.projectionMatrixInverse.copy(R.projectionMatrixInverse),k===null&&Y.isPerspectiveCamera&&(k={camera:Y,fov:Y.fov,zoom:Y.zoom}),ee(Y,I,Ue)};function ee(Y,ve,we){we===null?Y.matrix.copy(ve.matrixWorld):(Y.matrix.copy(we.matrixWorld),Y.matrix.invert(),Y.matrix.multiply(ve.matrixWorld)),Y.matrix.decompose(Y.position,Y.quaternion,Y.scale),Y.updateMatrixWorld(!0),Y.projectionMatrix.copy(ve.projectionMatrix),Y.projectionMatrixInverse.copy(ve.projectionMatrixInverse),Y.isPerspectiveCamera&&(Y.fov=kr*2*Math.atan(1/Y.projectionMatrix.elements[5]),Y.zoom=1)}this.getCamera=function(){return I},this.getFoveation=function(){if(!(d===null&&f===null))return l},this.setFoveation=function(Y){l=Y,d!==null&&(d.fixedFoveation=Y),f!==null&&f.fixedFoveation!==void 0&&(f.fixedFoveation=Y)},this.hasDepthSensing=function(){return m.texture!==null},this.getDepthSensingMesh=function(){return m.getMesh(I)},this.getCameraTexture=function(Y){return p[Y]};let oe=null;function Ee(Y,ve){if(u=ve.getViewerPose(c||a),g=ve,u!==null){let we=u.views;f!==null&&(e.setRenderTargetFramebuffer(M,f.framebuffer),e.setRenderTarget(M));let Ue=!1;we.length!==I.cameras.length&&(I.cameras.length=0,Ue=!0);for(let Be=0;Be<we.length;Be++){let je=we[Be],ot=null;if(f!==null)ot=f.getViewport(je);else{let he=h.getViewSubImage(d,je);ot=he.viewport,Be===0&&(e.setRenderTargetTextures(M,he.colorTexture,he.depthStencilTexture),e.setRenderTarget(M))}let te=O[Be];te===void 0&&(te=new Gt,te.layers.enable(Be),te.viewport=new xt,O[Be]=te),te.matrix.fromArray(je.transform.matrix),te.matrix.decompose(te.position,te.quaternion,te.scale),te.projectionMatrix.fromArray(je.projectionMatrix),te.projectionMatrixInverse.copy(te.projectionMatrix).invert(),te.viewport.set(ot.x,ot.y,ot.width,ot.height),Be===0&&(I.matrix.copy(te.matrix),I.matrix.decompose(I.position,I.quaternion,I.scale)),Ue===!0&&I.cameras.push(te)}let xe=s.enabledFeatures;if(xe&&xe.includes("depth-sensing")&&s.depthUsage=="gpu-optimized"&&y){h=n.getBinding();let Be=h.getDepthInformation(we[0]);Be&&Be.isValid&&Be.texture&&m.init(Be,s.renderState)}if(xe&&xe.includes("camera-access")&&y){e.state.unbindTexture(),h=n.getBinding();for(let Be=0;Be<we.length;Be++){let je=we[Be].camera;if(je){let ot=p[je];ot||(ot=new Hr,p[je]=ot);let te=h.getCameraImage(je);ot.sourceTexture=te}}}}for(let we=0;we<w.length;we++){let Ue=S[we],xe=w[we];Ue!==null&&xe!==void 0&&xe.update(Ue,ve,c||a)}oe&&oe(Y,ve),ve.detectedPlanes&&n.dispatchEvent({type:"planesdetected",data:ve}),g=null}let Ke=new Lf;Ke.setAnimationLoop(Ee),this.setAnimationLoop=function(Y){oe=Y},this.dispose=function(){}}},vx=new gt,Vf=new Xe;Vf.set(-1,0,0,0,1,0,0,0,1);function xx(i,e){function t(m,p){m.matrixAutoUpdate===!0&&m.updateMatrix(),p.value.copy(m.matrix)}function n(m,p){p.color.getRGB(m.fogColor.value,Iu(i)),p.isFog?(m.fogNear.value=p.near,m.fogFar.value=p.far):p.isFogExp2&&(m.fogDensity.value=p.density)}function s(m,p,x,T,M){p.isNodeMaterial?p.uniformsNeedUpdate=!1:p.isMeshBasicMaterial?r(m,p):p.isMeshLambertMaterial?(r(m,p),p.envMap&&(m.envMapIntensity.value=p.envMapIntensity)):p.isMeshToonMaterial?(r(m,p),h(m,p)):p.isMeshPhongMaterial?(r(m,p),u(m,p),p.envMap&&(m.envMapIntensity.value=p.envMapIntensity)):p.isMeshStandardMaterial?(r(m,p),d(m,p),p.isMeshPhysicalMaterial&&f(m,p,M)):p.isMeshMatcapMaterial?(r(m,p),g(m,p)):p.isMeshDepthMaterial?r(m,p):p.isMeshDistanceMaterial?(r(m,p),y(m,p)):p.isMeshNormalMaterial?r(m,p):p.isLineBasicMaterial?(a(m,p),p.isLineDashedMaterial&&o(m,p)):p.isPointsMaterial?l(m,p,x,T):p.isSpriteMaterial?c(m,p):p.isShadowMaterial?(m.color.value.copy(p.color),m.opacity.value=p.opacity):p.isShaderMaterial&&(p.uniformsNeedUpdate=!1)}function r(m,p){m.opacity.value=p.opacity,p.color&&m.diffuse.value.copy(p.color),p.emissive&&m.emissive.value.copy(p.emissive).multiplyScalar(p.emissiveIntensity),p.map&&(m.map.value=p.map,t(p.map,m.mapTransform)),p.alphaMap&&(m.alphaMap.value=p.alphaMap,t(p.alphaMap,m.alphaMapTransform)),p.bumpMap&&(m.bumpMap.value=p.bumpMap,t(p.bumpMap,m.bumpMapTransform),m.bumpScale.value=p.bumpScale,p.side===sn&&(m.bumpScale.value*=-1)),p.normalMap&&(m.normalMap.value=p.normalMap,t(p.normalMap,m.normalMapTransform),m.normalScale.value.copy(p.normalScale),p.side===sn&&m.normalScale.value.negate()),p.displacementMap&&(m.displacementMap.value=p.displacementMap,t(p.displacementMap,m.displacementMapTransform),m.displacementScale.value=p.displacementScale,m.displacementBias.value=p.displacementBias),p.emissiveMap&&(m.emissiveMap.value=p.emissiveMap,t(p.emissiveMap,m.emissiveMapTransform)),p.specularMap&&(m.specularMap.value=p.specularMap,t(p.specularMap,m.specularMapTransform)),p.alphaTest>0&&(m.alphaTest.value=p.alphaTest);let x=e.get(p),T=x.envMap,M=x.envMapRotation;T&&(m.envMap.value=T,m.envMapRotation.value.setFromMatrix4(vx.makeRotationFromEuler(M)).transpose(),T.isCubeTexture&&T.isRenderTargetTexture===!1&&m.envMapRotation.value.premultiply(Vf),m.reflectivity.value=p.reflectivity,m.ior.value=p.ior,m.refractionRatio.value=p.refractionRatio),p.lightMap&&(m.lightMap.value=p.lightMap,m.lightMapIntensity.value=p.lightMapIntensity,t(p.lightMap,m.lightMapTransform)),p.aoMap&&(m.aoMap.value=p.aoMap,m.aoMapIntensity.value=p.aoMapIntensity,t(p.aoMap,m.aoMapTransform))}function a(m,p){m.diffuse.value.copy(p.color),m.opacity.value=p.opacity,p.map&&(m.map.value=p.map,t(p.map,m.mapTransform))}function o(m,p){m.dashSize.value=p.dashSize,m.totalSize.value=p.dashSize+p.gapSize,m.scale.value=p.scale}function l(m,p,x,T){m.diffuse.value.copy(p.color),m.opacity.value=p.opacity,m.size.value=p.size*x,m.scale.value=T*.5,p.map&&(m.map.value=p.map,t(p.map,m.uvTransform)),p.alphaMap&&(m.alphaMap.value=p.alphaMap,t(p.alphaMap,m.alphaMapTransform)),p.alphaTest>0&&(m.alphaTest.value=p.alphaTest)}function c(m,p){m.diffuse.value.copy(p.color),m.opacity.value=p.opacity,m.rotation.value=p.rotation,p.map&&(m.map.value=p.map,t(p.map,m.mapTransform)),p.alphaMap&&(m.alphaMap.value=p.alphaMap,t(p.alphaMap,m.alphaMapTransform)),p.alphaTest>0&&(m.alphaTest.value=p.alphaTest)}function u(m,p){m.specular.value.copy(p.specular),m.shininess.value=Math.max(p.shininess,1e-4)}function h(m,p){p.gradientMap&&(m.gradientMap.value=p.gradientMap)}function d(m,p){m.metalness.value=p.metalness,p.metalnessMap&&(m.metalnessMap.value=p.metalnessMap,t(p.metalnessMap,m.metalnessMapTransform)),m.roughness.value=p.roughness,p.roughnessMap&&(m.roughnessMap.value=p.roughnessMap,t(p.roughnessMap,m.roughnessMapTransform)),p.envMap&&(m.envMapIntensity.value=p.envMapIntensity)}function f(m,p,x){m.ior.value=p.ior,p.diffuseRoughness>0&&(m.diffuseRoughness.value=p.diffuseRoughness,p.diffuseRoughnessMap&&(m.diffuseRoughnessMap.value=p.diffuseRoughnessMap,t(p.diffuseRoughnessMap,m.diffuseRoughnessMapTransform))),p.sheen>0&&(m.sheenColor.value.copy(p.sheenColor).multiplyScalar(p.sheen),m.sheenRoughness.value=p.sheenRoughness,p.sheenColorMap&&(m.sheenColorMap.value=p.sheenColorMap,t(p.sheenColorMap,m.sheenColorMapTransform)),p.sheenRoughnessMap&&(m.sheenRoughnessMap.value=p.sheenRoughnessMap,t(p.sheenRoughnessMap,m.sheenRoughnessMapTransform))),p.clearcoat>0&&(m.clearcoat.value=p.clearcoat,m.clearcoatRoughness.value=p.clearcoatRoughness,p.clearcoatMap&&(m.clearcoatMap.value=p.clearcoatMap,t(p.clearcoatMap,m.clearcoatMapTransform)),p.clearcoatRoughnessMap&&(m.clearcoatRoughnessMap.value=p.clearcoatRoughnessMap,t(p.clearcoatRoughnessMap,m.clearcoatRoughnessMapTransform)),p.clearcoatNormalMap&&(m.clearcoatNormalMap.value=p.clearcoatNormalMap,t(p.clearcoatNormalMap,m.clearcoatNormalMapTransform),m.clearcoatNormalScale.value.copy(p.clearcoatNormalScale),p.side===sn&&m.clearcoatNormalScale.value.negate())),p.dispersion>0&&(m.dispersion.value=p.dispersion),p.retroreflectivity>0&&(m.retroreflectivity.value=p.retroreflectivity),p.iridescence>0&&(m.iridescence.value=p.iridescence,m.iridescenceIOR.value=p.iridescenceIOR,m.iridescenceThicknessMinimum.value=p.iridescenceThicknessMinimum,m.iridescenceThicknessMaximum.value=p.iridescenceThicknessMaximum,p.iridescenceMap&&(m.iridescenceMap.value=p.iridescenceMap,t(p.iridescenceMap,m.iridescenceMapTransform)),p.iridescenceThicknessMap&&(m.iridescenceThicknessMap.value=p.iridescenceThicknessMap,t(p.iridescenceThicknessMap,m.iridescenceThicknessMapTransform))),p.transmission>0&&(m.transmission.value=p.transmission,m.transmissionSamplerMap.value=x.texture,m.transmissionSamplerSize.value.set(x.width,x.height),p.transmissionMap&&(m.transmissionMap.value=p.transmissionMap,t(p.transmissionMap,m.transmissionMapTransform)),m.thickness.value=p.thickness,p.thicknessMap&&(m.thicknessMap.value=p.thicknessMap,t(p.thicknessMap,m.thicknessMapTransform)),m.attenuationDistance.value=p.attenuationDistance,m.attenuationColor.value.copy(p.attenuationColor)),p.anisotropy>0&&(m.anisotropyVector.value.set(p.anisotropy*Math.cos(p.anisotropyRotation),p.anisotropy*Math.sin(p.anisotropyRotation)),p.anisotropyMap&&(m.anisotropyMap.value=p.anisotropyMap,t(p.anisotropyMap,m.anisotropyMapTransform))),m.specularIntensity.value=p.specularIntensity,m.specularColor.value.copy(p.specularColor),p.specularColorMap&&(m.specularColorMap.value=p.specularColorMap,t(p.specularColorMap,m.specularColorMapTransform)),p.specularIntensityMap&&(m.specularIntensityMap.value=p.specularIntensityMap,t(p.specularIntensityMap,m.specularIntensityMapTransform))}function g(m,p){p.matcap&&(m.matcap.value=p.matcap)}function y(m,p){let x=e.get(p).light;m.referencePosition.value.setFromMatrixPosition(x.matrixWorld),m.nearDistance.value=x.shadow.camera.near,m.farDistance.value=x.shadow.camera.far}return{refreshFogUniforms:n,refreshMaterialUniforms:s}}function _x(i,e,t,n){let s={},r={};function a(x,T){let M=T.program;n.uniformBlockBinding(x,M,s[x.id])}function o(x,T){let M=s[x.id];M===void 0&&(g(x),M=l(x),s[x.id]=M,x.addEventListener("dispose",m));let w=T.program;n.updateUBOMapping(x,w);let S=e.render.frame;r[x.id]!==S&&(c(x),r[x.id]=S)}function l(x){let T=i.createBuffer(),M=x.__size,w=x.usage;return i.bindBuffer(i.UNIFORM_BUFFER,T),i.bufferData(i.UNIFORM_BUFFER,M,w),i.bindBuffer(i.UNIFORM_BUFFER,null),T}function c(x){let T=s[x.id],M=x.uniforms,w=x.__cache;i.bindBuffer(i.UNIFORM_BUFFER,T);for(let S=0,v=M.length;S<v;S++){let E=M[S];if(Array.isArray(E))for(let k=0,R=E.length;k<R;k++)u(E[k],S,k,w);else u(E,S,0,w)}i.bindBuffer(i.UNIFORM_BUFFER,null)}function u(x,T,M,w){if(d(x,T,M,w)===!0){let S=x.__offset,v=x.value;if(Array.isArray(v)){let E=0;for(let k=0;k<v.length;k++){let R=v[k],D=y(R,!0);h(R,x.__data,E),E+=D.storage/Float32Array.BYTES_PER_ELEMENT}}else h(v,x.__data,0);i.bufferSubData(i.UNIFORM_BUFFER,S,x.__data)}}function h(x,T,M){typeof x=="number"||typeof x=="boolean"?T[M]=x:x.isMatrix3?(T[M]=x.elements[0],T[M+1]=x.elements[1],T[M+2]=x.elements[2],T[M+3]=0,T[M+4]=x.elements[3],T[M+5]=x.elements[4],T[M+6]=x.elements[5],T[M+7]=0,T[M+8]=x.elements[6],T[M+9]=x.elements[7],T[M+10]=x.elements[8],T[M+11]=0):ArrayBuffer.isView(x)?T.set(x.subarray(0,T.length-M),M):x.toArray(T,M)}function d(x,T,M,w){let S=x.value,v=T+"_"+M;if(Array.isArray(S)){w[v]===void 0&&(w[v]=[]);let E=w[v],k=!1;for(let R=0;R<S.length;R++)f(S[R],E,R)===!0&&(k=!0);return k}return f(S,w,v)}function f(x,T,M){if(T[M]===void 0)return typeof x=="number"||typeof x=="boolean"?T[M]=x:ArrayBuffer.isView(x)?T[M]=x.slice():T[M]=x.clone(),!0;{let w=T[M];if(typeof x=="number"||typeof x=="boolean"){if(w!==x)return T[M]=x,!0}else{if(ArrayBuffer.isView(x))return!0;if(w.equals(x)===!1)return w.copy(x),!0}}return!1}function g(x){let T=x.uniforms,M=0,w=16;for(let v=0,E=T.length;v<E;v++){let k=Array.isArray(T[v])?T[v]:[T[v]];for(let R=0,D=k.length;R<D;R++){let O=k[R],I=Array.isArray(O.value)?O.value:[O.value],U=Array.isArray(T[v])||Array.isArray(O.value),F=M;for(let B=0,j=I.length;B<j;B++){let W=I[B],ee=y(W,U),oe=M%w,Ee=oe%ee.boundary,Ke=oe+Ee;M+=Ee,Ke!==0&&w-Ke<ee.storage&&(M+=w-Ke),B===0&&(F=M),M+=ee.storage}let X=O.type==="int"?Int32Array:O.type==="uint"?Uint32Array:Float32Array;O.__data=new X((M-F)/Float32Array.BYTES_PER_ELEMENT),O.__offset=F}}let S=M%w;return S>0&&(M+=w-S),x.__size=M,x.__cache={},this}function y(x,T){let M={boundary:0,storage:0};return typeof x=="number"||typeof x=="boolean"?(M.boundary=4,M.storage=4):x.isVector2?(M.boundary=8,M.storage=8):x.isVector3||x.isColor?(M.boundary=16,M.storage=12):x.isVector4?(M.boundary=16,M.storage=16):x.isMatrix3?(M.boundary=16,M.storage=48):x.isMatrix4?(M.boundary=16,M.storage=64):x.isTexture?Ge("WebGLRenderer: Texture samplers can not be part of an uniforms group."):ArrayBuffer.isView(x)?(M.boundary=16,M.storage=x.byteLength):Ge("WebGLRenderer: Unsupported uniform value type.",x),T===!0&&(M.boundary=16,M.storage=Math.ceil(M.storage/16)*16),M}function m(x){let T=x.target;T.removeEventListener("dispose",m),i.deleteBuffer(s[T.id]),delete s[T.id],delete r[T.id]}function p(){for(let x in s)i.deleteBuffer(s[x]);s={},r={}}return{bind:a,update:o,dispose:p}}var bx=new Uint16Array([12469,15057,12620,14925,13266,14620,13807,14376,14323,13990,14545,13625,14713,13328,14840,12882,14931,12528,14996,12233,15039,11829,15066,11525,15080,11295,15085,10976,15082,10705,15073,10495,13880,14564,13898,14542,13977,14430,14158,14124,14393,13732,14556,13410,14702,12996,14814,12596,14891,12291,14937,11834,14957,11489,14958,11194,14943,10803,14921,10506,14893,10278,14858,9960,14484,14039,14487,14025,14499,13941,14524,13740,14574,13468,14654,13106,14743,12678,14818,12344,14867,11893,14889,11509,14893,11180,14881,10751,14852,10428,14812,10128,14765,9754,14712,9466,14764,13480,14764,13475,14766,13440,14766,13347,14769,13070,14786,12713,14816,12387,14844,11957,14860,11549,14868,11215,14855,10751,14825,10403,14782,10044,14729,9651,14666,9352,14599,9029,14967,12835,14966,12831,14963,12804,14954,12723,14936,12564,14917,12347,14900,11958,14886,11569,14878,11247,14859,10765,14828,10401,14784,10011,14727,9600,14660,9289,14586,8893,14508,8533,15111,12234,15110,12234,15104,12216,15092,12156,15067,12010,15028,11776,14981,11500,14942,11205,14902,10752,14861,10393,14812,9991,14752,9570,14682,9252,14603,8808,14519,8445,14431,8145,15209,11449,15208,11451,15202,11451,15190,11438,15163,11384,15117,11274,15055,10979,14994,10648,14932,10343,14871,9936,14803,9532,14729,9218,14645,8742,14556,8381,14461,8020,14365,7603,15273,10603,15272,10607,15267,10619,15256,10631,15231,10614,15182,10535,15118,10389,15042,10167,14963,9787,14883,9447,14800,9115,14710,8665,14615,8318,14514,7911,14411,7507,14279,7198,15314,9675,15313,9683,15309,9712,15298,9759,15277,9797,15229,9773,15166,9668,15084,9487,14995,9274,14898,8910,14800,8539,14697,8234,14590,7790,14479,7409,14367,7067,14178,6621,15337,8619,15337,8631,15333,8677,15325,8769,15305,8871,15264,8940,15202,8909,15119,8775,15022,8565,14916,8328,14804,8009,14688,7614,14569,7287,14448,6888,14321,6483,14088,6171,15350,7402,15350,7419,15347,7480,15340,7613,15322,7804,15287,7973,15229,8057,15148,8012,15046,7846,14933,7611,14810,7357,14682,7069,14552,6656,14421,6316,14251,5948,14007,5528,15356,5942,15356,5977,15353,6119,15348,6294,15332,6551,15302,6824,15249,7044,15171,7122,15070,7050,14949,6861,14818,6611,14679,6349,14538,6067,14398,5651,14189,5311,13935,4958,15359,4123,15359,4153,15356,4296,15353,4646,15338,5160,15311,5508,15263,5829,15188,6042,15088,6094,14966,6001,14826,5796,14678,5543,14527,5287,14377,4985,14133,4586,13869,4257,15360,1563,15360,1642,15358,2076,15354,2636,15341,3350,15317,4019,15273,4429,15203,4732,15105,4911,14981,4932,14836,4818,14679,4621,14517,4386,14359,4156,14083,3795,13808,3437,15360,122,15360,137,15358,285,15355,636,15344,1274,15322,2177,15281,2765,15215,3223,15120,3451,14995,3569,14846,3567,14681,3466,14511,3305,14344,3121,14037,2800,13753,2467,15360,0,15360,1,15359,21,15355,89,15346,253,15325,479,15287,796,15225,1148,15133,1492,15008,1749,14856,1882,14685,1886,14506,1783,14324,1608,13996,1398,13702,1183]),jn=null;function Mx(){return jn===null&&(jn=new Lo(bx,16,16,Ui,Nn),jn.name="DFG_LUT",jn.minFilter=en,jn.magFilter=en,jn.wrapS=Hn,jn.wrapT=Hn,jn.generateMipmaps=!1,jn.needsUpdate=!0),jn}var js=class{constructor(e={}){let{canvas:t=Zd(),context:n=null,depth:s=!0,stencil:r=!1,alpha:a=!1,antialias:o=!1,premultipliedAlpha:l=!0,preserveDrawingBuffer:c=!1,powerPreference:u="default",failIfMajorPerformanceCaveat:h=!1,reversedDepthBuffer:d=!1,outputBufferType:f=un}=e;this.isWebGLRenderer=!0;let g;if(n!==null){if(typeof WebGLRenderingContext<"u"&&n instanceof WebGLRenderingContext)throw new Error("THREE.WebGLRenderer: WebGL 1 is not supported since r163.");g=n.getContextAttributes().alpha}else g=a;let y=f,m=new Set([cl,ll,ol]),p=new Set([un,Ln,$s,ls,rl,al]),x=new Uint32Array(4),T=new Int32Array(4),M={textures:[],min:[],max:[],resolution:[],intensity:[]},w=null,S=null,v=[],E=[],k=null;this.domElement=t,this.debug={checkShaderErrors:!0,diagnostics:{keywords:!1},onShaderError:null},this.autoClear=!0,this.autoClearColor=!0,this.autoClearDepth=!0,this.autoClearStencil=!0,this.sortObjects=!0,this.clippingPlanes=[],this.localClippingEnabled=!1,this.toneMapping=Zn,this.toneMappingExposure=1,this.transmissionResolutionScale=1;let R=this,D=!1,O=null,I=null,U=null,F=null;this._outputColorSpace=Yt;let X=0,B=0,j=null,W=-1,ee=null,oe=new xt,Ee=new xt,Ke=null,Y=new Ze(0),ve=0,we=t.width,Ue=t.height,xe=1,Oe=null,Mt=null,Be=new xt(0,0,we,Ue),je=new xt(0,0,we,Ue),ot=!1,te=new Ci,he=new No,le=!1,Te=!1,ge=new gt,qe=new P,Ne=new xt,tt={background:null,fog:null,environment:null,overrideMaterial:null,isScene:!0},st=!1;function ct(){return j===null?xe:1}let N=n;function It(b,L){return t.getContext(b,L)}let nt,pt,ce,At,ze,We,A,_,z,ie,Q,ue,fe,$,Z,de,Re,C,q,se,ae,ye,_e;try{let b={alpha:!0,depth:s,stencil:r,antialias:o,premultipliedAlpha:l,preserveDrawingBuffer:c,powerPreference:u,failIfMajorPerformanceCaveat:h};if("setAttribute"in t&&t.setAttribute("data-engine",`three.js r${"188"}`),t.addEventListener("webglcontextlost",Ye,!1),t.addEventListener("webglcontextrestored",ke,!1),t.addEventListener("webglcontextcreationerror",be,!1),N===null){let L="webgl2";if(N=It(L,b),N===null)throw It(L)?new Error("THREE.WebGLRenderer: Error creating WebGL context with your selected attributes."):new Error("THREE.WebGLRenderer: Error creating WebGL context.")}He()}catch(b){throw t.removeEventListener("webglcontextlost",Ye,!1),t.removeEventListener("webglcontextrestored",ke,!1),t.removeEventListener("webglcontextcreationerror",be,!1),Fe("WebGLRenderer: "+b.message),b}function He(){nt=new Ly(N),nt.init(),ae=new mx(N,nt),pt=new My(N,nt,e,ae),ce=new fx(N,nt),pt.reversedDepthBuffer&&d&&ce.buffers.depth.setReversed(!0),I=N.createFramebuffer(),U=N.createFramebuffer(),F=N.createFramebuffer(),At=new Uy(N),ze=new Qv,We=new px(N,nt,ce,ze,pt,ae,At),A=new ky(R),_=new Dm(N),ye=new _y(N,_),z=new Ny(N,_,At,ye),ie=new Fy(N,z,_,ye,At),C=new Oy(N,pt,We),Z=new Sy(ze),Q=new jv(R,A,nt,pt,ye,Z),ue=new xx(R,ze),fe=new tx,$=new ox(nt),Re=new xy(R,A,ce,ie,g,l),de=new dx(R,ie,pt),_e=new _x(N,At,pt,ce),q=new by(N,nt,At),se=new Dy(N,nt,At),At.programs=Q.programs,R.capabilities=pt,R.extensions=nt,R.properties=ze,R.renderLists=fe,R.shadowMap=de,R.state=ce,R.info=At}y!==un&&(k=new zy(y,t.width,t.height,o,s,r));let re=new Zu(R,N);this.xr=re,this.getContext=function(){return N},this.getContextAttributes=function(){return N.getContextAttributes()},this.forceContextLoss=function(){let b=nt.get("WEBGL_lose_context");b&&b.loseContext()},this.forceContextRestore=function(){let b=nt.get("WEBGL_lose_context");b&&b.restoreContext()},this.getPixelRatio=function(){return xe},this.setPixelRatio=function(b){b===void 0||b===xe||(xe=b,this.setSize(we,Ue,!1))},this.getSize=function(b){return b.set(we,Ue)},this.setSize=function(b,L,V=!0){if(re.isPresenting){Ge("WebGLRenderer: Can't change size while VR device is presenting.");return}we=b,Ue=L,t.width=Math.floor(b*xe),t.height=Math.floor(L*xe),V===!0&&(t.style.width=b+"px",t.style.height=L+"px"),k!==null&&k.setSize(t.width,t.height),this.setViewport(0,0,b,L)},this.getDrawingBufferSize=function(b){return b.set(we*xe,Ue*xe).floor()},this.setDrawingBufferSize=function(b,L,V){we=b,Ue=L,xe=V,t.width=Math.floor(b*V),t.height=Math.floor(L*V),k!==null&&k.setSize(t.width,t.height),this.setViewport(0,0,b,L)},this.setEffects=function(b){if(y===un){Fe("WebGLRenderer: setEffects() requires outputBufferType set to HalfFloatType or FloatType.");return}if(b){for(let L=0;L<b.length;L++)if(b[L].isOutputPass===!0){Ge("WebGLRenderer: OutputPass is not needed in setEffects(). Tone mapping and color space conversion are applied automatically.");break}}k.setEffects(b||[])},this.getCurrentViewport=function(b){return b.copy(oe)},this.getViewport=function(b){return b.copy(Be)},this.setViewport=function(b,L,V,H){b.isVector4?Be.set(b.x,b.y,b.z,b.w):Be.set(b,L,V,H),ce.viewport(oe.copy(Be).multiplyScalar(ct()).round())},this.getScissor=function(b){return b.copy(je)},this.setScissor=function(b,L,V,H){b.isVector4?je.set(b.x,b.y,b.z,b.w):je.set(b,L,V,H),ce.scissor(Ee.copy(je).multiplyScalar(ct()).round())},this.getScissorTest=function(){return ot},this.setScissorTest=function(b){ce.setScissorTest(ot=b)},this.setOpaqueSort=function(b){Oe=b},this.setTransparentSort=function(b){Mt=b},this.getClearColor=function(b){return b.copy(Re.getClearColor())},this.setClearColor=function(){Re.setClearColor(...arguments)},this.getClearAlpha=function(){return Re.getClearAlpha()},this.setClearAlpha=function(){Re.setClearAlpha(...arguments)},this.clear=function(b=!0,L=!0,V=!0){let H=0;if(b){let G=!1;if(j!==null){let pe=j.texture.format;G=m.has(pe)}if(G){let pe=j.texture.type,Ce=p.has(pe),me=Re.getClearColor(),Se=Re.getClearAlpha(),De=me.r,Ve=me.g,rt=me.b;Ce?(x[0]=De,x[1]=Ve,x[2]=rt,x[3]=Se,N.clearBufferuiv(N.COLOR,0,x)):(T[0]=De,T[1]=Ve,T[2]=rt,T[3]=Se,N.clearBufferiv(N.COLOR,0,T))}else H|=N.COLOR_BUFFER_BIT}L&&(H|=N.DEPTH_BUFFER_BIT,this.state.buffers.depth.setMask(!0)),V&&(H|=N.STENCIL_BUFFER_BIT,this.state.buffers.stencil.setMask(4294967295)),H!==0&&N.clear(H)},this.clearColor=function(){this.clear(!0,!1,!1)},this.clearDepth=function(){this.clear(!1,!0,!1)},this.clearStencil=function(){this.clear(!1,!1,!0)},this.setNodesHandler=function(b){b.setRenderer(this),O=b},this.dispose=function(){t.removeEventListener("webglcontextlost",Ye,!1),t.removeEventListener("webglcontextrestored",ke,!1),t.removeEventListener("webglcontextcreationerror",be,!1),k!==null&&k.dispose(),Re.dispose(),fe.dispose(),$.dispose(),We.dispose(),ze.dispose(),A.dispose(),ie.dispose(),z.dispose(),ye.dispose(),_e.dispose(),Q.dispose(),re.dispose(),re.removeEventListener("sessionstart",mh),re.removeEventListener("sessionend",gh),Vi.stop()};function Ye(b){b.preventDefault(),Ir("WebGLRenderer: Context Lost."),D=!0}function ke(){Ir("WebGLRenderer: Context Restored."),D=!1;let b=At.autoReset,L=de.enabled,V=de.autoUpdate,H=de.needsUpdate,G=de.type;He(),At.autoReset=b,de.enabled=L,de.autoUpdate=V,de.needsUpdate=H,de.type=G}function be(b){Fe("WebGLRenderer: A WebGL context could not be created. Reason: ",b.statusMessage)}function $e(b){let L=b.target;L.removeEventListener("dispose",$e),kt(L)}function kt(b){wn(b),ze.remove(b)}function wn(b){let L=ze.get(b).programs;L!==void 0&&(L.forEach(function(V){Q.releaseProgram(V)}),(b.isShaderMaterial||b.isNodeMaterial)&&Q.releaseShaderCache(b))}this.renderBufferDirect=function(b,L,V,H,G,pe){L===null&&(L=tt);let Ce=G.isMesh&&G.matrixWorld.determinantAffine()<0,me=_p(b,L,V,H,G);ce.setMaterial(H,Ce);let Se=V.index,De=1;if(H.wireframe===!0){if(Se=z.getWireframeAttribute(V),Se===void 0)return;De=2}let Ve=V.drawRange,rt=V.attributes.position,Ie=Ve.start*De,it=(Ve.start+Ve.count)*De;pe!==null&&(Ie=Math.max(Ie,pe.start*De),it=Math.min(it,(pe.start+pe.count)*De)),Se!==null?(Ie=Math.max(Ie,0),it=Math.min(it,Se.count)):rt!=null&&(Ie=Math.max(Ie,0),it=Math.min(it,rt.count));let Rt=it-Ie;if(Rt<0||Rt===1/0)return;ye.setup(G,H,me,V,Se);let vt,mt=q;if(Se!==null&&(vt=_.get(Se),mt=se,mt.setIndex(vt)),G.isMesh)H.wireframe===!0?(ce.setLineWidth(H.wireframeLinewidth*ct()),mt.setMode(N.LINES)):mt.setMode(N.TRIANGLES);else if(G.isLine){let Wt=H.linewidth;Wt===void 0&&(Wt=1),ce.setLineWidth(Wt*ct()),G.isLineSegments?mt.setMode(N.LINES):G.isLineLoop?mt.setMode(N.LINE_LOOP):mt.setMode(N.LINE_STRIP)}else G.isPoints?mt.setMode(N.POINTS):G.isSprite&&mt.setMode(N.TRIANGLES);if(G.isBatchedMesh)if(nt.get("WEBGL_multi_draw"))mt.renderMultiDraw(G._multiDrawStarts,G._multiDrawCounts,G._multiDrawCount);else{let Wt=G._multiDrawStarts,Pe=G._multiDrawCounts,jt=G._multiDrawCount,ut=Se?_.get(Se).bytesPerElement:1,Wi=ze.get(H).currentProgram.getUniforms();for(let Xt=0;Xt<jt;Xt++)Wi.setValue(N,"_gl_DrawID",Xt),mt.render(Wt[Xt]/ut,Pe[Xt])}else if(G.isInstancedMesh)mt.renderInstances(Ie,Rt,G.count);else if(V.isInstancedBufferGeometry){let Wt=V._maxInstanceCount!==void 0?V._maxInstanceCount:1/0,Pe=Math.min(V.instanceCount,Wt);mt.renderInstances(Ie,Rt,Pe)}else mt.render(Ie,Rt)};function ph(b,L,V,H){O!==null&&b.isNodeMaterial&&O.setObject(H,b),le===!0&&Z.setState(b,V,!1),b.transparent===!0&&b.side===rn&&b.forceSinglePass===!1?(b.side=sn,b.needsUpdate=!0,pr(b,L,H),b.side=Ni,b.needsUpdate=!0,pr(b,L,H),b.side=rn):pr(b,L,H)}this.compile=function(b,L,V=null){V===null&&(V=b),O!==null&&O.renderStart(b,L,V),S=$.get(V),S.init(L),E.push(S),V.traverseVisible(function(G){G.isLight&&G.layers.test(L.layers)&&(S.pushLight(G),G.castShadow&&S.pushShadow(G))}),b!==V&&b.traverseVisible(function(G){G.isLight&&G.layers.test(L.layers)&&(S.pushLight(G),G.castShadow&&S.pushShadow(G))}),S.setupLights(),O!==null&&O.updateLights(S.state.lightsArray),Te=this.localClippingEnabled,le=Z.init(this.clippingPlanes,Te),le===!0&&Z.setGlobalState(this.clippingPlanes,L),O!==null&&de.render(S.state.shadowsArray,V,L);let H=new Set;return b.traverse(function(G){if(!(G.isMesh||G.isPoints||G.isLine||G.isSprite))return;let pe=G.material;if(pe)if(Array.isArray(pe))for(let Ce=0;Ce<pe.length;Ce++){let me=pe[Ce];ph(me,V,L,G),H.add(me)}else ph(pe,V,L,G),H.add(pe)}),S=E.pop(),O!==null&&O.renderEnd(),H},this.compileAsync=function(b,L,V=null){let H=this.compile(b,L,V);return new Promise(G=>{function pe(){if(H.forEach(function(Ce){let Se=ze.get(Ce).currentProgram;(Se===void 0||Se.isReady())&&H.delete(Ce)}),H.size===0){G(b);return}setTimeout(pe,10)}nt.get("KHR_parallel_shader_compile")!==null?pe():setTimeout(pe,10)})};let cc=null;function vp(b){cc&&cc(b)}function mh(){Vi.stop()}function gh(){Vi.start()}let Vi=new Lf;Vi.setAnimationLoop(vp),typeof self<"u"&&Vi.setContext(self),this.setAnimationLoop=function(b){cc=b,re.setAnimationLoop(b),b===null?Vi.stop():Vi.start()},re.addEventListener("sessionstart",mh),re.addEventListener("sessionend",gh),this.render=function(b,L){if(L!==void 0&&L.isCamera!==!0){Fe("WebGLRenderer.render: camera is not an instance of THREE.Camera.");return}if(D===!0)return;O!==null&&O.renderStart(b,L);let V=re.enabled===!0&&re.isPresenting===!0,H=k!==null&&(j===null||V)&&k.begin(R,j);if(b.matrixWorldAutoUpdate===!0&&b.updateMatrixWorld(),L.parent===null&&L.matrixWorldAutoUpdate===!0&&L.updateMatrixWorld(),re.enabled===!0&&re.isPresenting===!0&&(k===null||k.isCompositing()===!1)&&(re.cameraAutoUpdate===!0&&re.updateCamera(L),L=re.getCamera()),b.isScene===!0&&b.onBeforeRender(R,b,L,j),S=$.get(b,E.length),S.init(L),S.state.textureUnits=We.getTextureUnits(),E.push(S),ge.multiplyMatrices(L.projectionMatrix,L.matrixWorldInverse),L.isArrayCamera?he.setFromArrayCamera(L):te.setFromProjectionMatrix(ge,xn,L.reversedDepth),Te=this.localClippingEnabled,le=Z.init(this.clippingPlanes,Te),w=fe.get(b,v.length),w.init(),v.push(w),this.info.render.frame++,re.enabled===!0&&re.isPresenting===!0){let Ce=R.xr.getDepthSensingMesh();Ce!==null&&uc(Ce,L,-1/0,R.sortObjects)}uc(b,L,0,R.sortObjects),w.finish(),O!==null&&O.updateLights(S.state.lightsArray),R.sortObjects===!0&&w.sort(Oe,Mt),st=re.enabled===!1||re.isPresenting===!1||re.hasDepthSensing()===!1,st&&Re.addToRenderList(w,b),this.info.autoReset===!0&&this.info.reset(),le===!0&&Z.beginShadows();let G=S.state.shadowsArray;if(de.render(G,b,L),le===!0&&Z.endShadows(),(H&&k.hasRenderPass())===!1){let Ce=w.opaque,me=w.transmissive;if(S.setupLights(),L.isArrayCamera){let Se=L.cameras;if(me.length>0)for(let De=0,Ve=Se.length;De<Ve;De++){let rt=Se[De];vh(Ce,me,b,rt)}st&&Re.render(b);for(let De=0,Ve=Se.length;De<Ve;De++){let rt=Se[De];yh(w,b,rt,rt.viewport)}}else me.length>0&&vh(Ce,me,b,L),st&&Re.render(b),yh(w,b,L)}j!==null&&B===0&&(We.updateMultisampleRenderTarget(j),We.updateRenderTargetMipmap(j)),H&&k.end(R),b.isScene===!0&&b.onAfterRender(R,b,L),ye.resetDefaultState(),W=-1,ee=null,E.pop(),E.length>0?(S=E[E.length-1],We.setTextureUnits(S.state.textureUnits),le===!0&&Z.setGlobalState(R.clippingPlanes,S.state.camera)):S=null,v.pop(),v.length>0?w=v[v.length-1]:w=null,O!==null&&O.renderEnd()};function uc(b,L,V,H){if(b.visible===!1)return;if(b.layers.test(L.layers)){if(b.isGroup)V=b.renderOrder;else if(b.isLOD)b.autoUpdate===!0&&b.update(L);else if(b.isLight)S.pushLight(b),b.castShadow&&S.pushShadow(b);else if(b.isSprite){let Ce=L.isArrayCamera?he:te;if(!b.frustumCulled||b.intersectsFrustum(Ce)){H&&Ne.setFromMatrixPosition(b.matrixWorld).applyMatrix4(ge);let me=ie.update(b),Se=b.material;Se.visible&&w.push(b,me,Se,V,Ne.z,null,L)}}else if(b.isMesh||b.isLine||b.isPoints){let Ce=L.isArrayCamera?he:te;if(!b.frustumCulled||b.intersectsFrustum(Ce)){let me=ie.update(b),Se=b.material;if(H&&(b.boundingSphere!==void 0?(b.boundingSphere===null&&b.computeBoundingSphere(),Ne.copy(b.boundingSphere.center)):(me.boundingSphere===null&&me.computeBoundingSphere(),Ne.copy(me.boundingSphere.center)),Ne.applyMatrix4(b.matrixWorld).applyMatrix4(ge)),Array.isArray(Se)){let De=me.groups;for(let Ve=0,rt=De.length;Ve<rt;Ve++){let Ie=De[Ve],it=Se[Ie.materialIndex];it&&it.visible&&w.push(b,me,it,V,Ne.z,Ie,L)}}else Se.visible&&w.push(b,me,Se,V,Ne.z,null,L)}}}let pe=b.children;for(let Ce=0,me=pe.length;Ce<me;Ce++)uc(pe[Ce],L,V,H)}function yh(b,L,V,H){let{opaque:G,transmissive:pe,transparent:Ce}=b;S.setupLightsView(V),le===!0&&Z.setGlobalState(R.clippingPlanes,V),H&&ce.viewport(oe.copy(H)),G.length>0&&Aa(G,L,V),pe.length>0&&Aa(pe,L,V),Ce.length>0&&Aa(Ce,L,V),ce.buffers.depth.setTest(!0),ce.buffers.depth.setMask(!0),ce.buffers.color.setMask(!0),ce.setPolygonOffset(!1)}function vh(b,L,V,H){if((V.isScene===!0?V.overrideMaterial:null)!==null)return;if(S.state.transmissionRenderTarget[H.id]===void 0){let Ie=nt.has("EXT_color_buffer_half_float")||nt.has("EXT_color_buffer_float");S.state.transmissionRenderTarget[H.id]=new pn(1,1,{generateMipmaps:!0,type:Ie?Nn:un,minFilter:os,samples:Math.max(4,pt.samples),stencilBuffer:r,resolveDepthBuffer:!1,resolveStencilBuffer:!1,storeMultisampledDepthBuffer:!1,storeMultisampledStencilBuffer:!1,colorSpace:at.workingColorSpace})}let pe=S.state.transmissionRenderTarget[H.id],Ce=H.viewport||oe;pe.setSize(Ce.z*R.transmissionResolutionScale,Ce.w*R.transmissionResolutionScale);let me=R.getRenderTarget(),Se=R.getActiveCubeFace(),De=R.getActiveMipmapLevel();R.setRenderTarget(pe),R.getClearColor(Y),ve=R.getClearAlpha(),ve<1&&R.setClearColor(16777215,.5),R.clear(),st&&Re.render(V);let Ve=R.toneMapping;R.toneMapping=Zn;let rt=H.viewport;if(H.viewport!==void 0&&(H.viewport=void 0),S.setupLightsView(H),le===!0&&Z.setGlobalState(R.clippingPlanes,H),Aa(b,V,H),We.updateMultisampleRenderTarget(pe),We.updateRenderTargetMipmap(pe),nt.has("WEBGL_multisampled_render_to_texture")===!1){let Ie=!1;for(let it=0,Rt=L.length;it<Rt;it++){let vt=L[it],{object:mt,geometry:Wt,material:Pe,group:jt}=vt;if(Pe.side===rn&&mt.layers.test(H.layers)){let ut=Pe.side;Pe.side=sn,Pe.needsUpdate=!0,xh(mt,V,H,Wt,Pe,jt),Pe.side=ut,Pe.needsUpdate=!0,Ie=!0}}Ie===!0&&(We.updateMultisampleRenderTarget(pe),We.updateRenderTargetMipmap(pe))}R.setRenderTarget(me,Se,De),R.setClearColor(Y,ve),rt!==void 0&&(H.viewport=rt),R.toneMapping=Ve}function Aa(b,L,V){let H=L.isScene===!0?L.overrideMaterial:null;for(let G=0,pe=b.length;G<pe;G++){let Ce=b[G],{object:me,geometry:Se,group:De}=Ce,Ve=Ce.material;Ve.allowOverride===!0&&H!==null&&(Ve=H),me.layers.test(V.layers)&&xh(me,L,V,Se,Ve,De)}}function xh(b,L,V,H,G,pe){O!==null&&G.isNodeMaterial&&O.setObject(b,G),b.onBeforeRender(R,L,V,H,G,pe),b.modelViewMatrix.multiplyMatrices(V.matrixWorldInverse,b.matrixWorld),b.normalMatrix.getNormalMatrix(b.modelViewMatrix),G.onBeforeRender(R,L,V,H,b,pe),G.transparent===!0&&G.side===rn&&G.forceSinglePass===!1?(G.side=sn,G.needsUpdate=!0,R.renderBufferDirect(V,L,H,G,b,pe),G.side=Ni,G.needsUpdate=!0,R.renderBufferDirect(V,L,H,G,b,pe),G.side=rn):R.renderBufferDirect(V,L,H,G,b,pe),b.onAfterRender(R,L,V,H,G,pe)}function _h(b){let L=0;for(let V of b)V.texture!==null&&L++;return L}function pr(b,L,V){L.isScene!==!0&&(L=tt);let H=ze.get(b),G=S.state.lights,pe=S.state.shadowsArray,Ce=G.state.version,me=Q.getParameters(b,G.state,pe,L,V,S.state.lightProbeGridArray),Se=Q.getProgramCacheKey(me),De=H.programs;H.environment=b.isMeshStandardMaterial||b.isMeshLambertMaterial||b.isMeshPhongMaterial?L.environment:null,H.fog=L.fog;let Ve=b.isMeshStandardMaterial||b.isMeshLambertMaterial&&!b.envMap||b.isMeshPhongMaterial&&!b.envMap;H.envMap=A.get(b.envMap||H.environment,Ve),H.envMapRotation=H.environment!==null&&b.envMap===null?L.environmentRotation:b.envMapRotation,De===void 0&&(b.addEventListener("dispose",$e),De=new Map,H.programs=De,H.programVariants=new Map);let rt=De.get(Se);if(rt!==void 0){if(H.currentProgram===rt&&H.lightsStateVersion===Ce)return Mh(b,me),rt}else me.uniforms=Q.getUniforms(b),O!==null&&b.isNodeMaterial&&O.build(b,V,me),b.onBeforeCompile(me,R),rt=Q.acquireProgram(me,Se),De.set(Se,rt),H.uniforms=me.uniforms;let Ie=H.uniforms;return(!b.isShaderMaterial&&!b.isRawShaderMaterial||b.clipping===!0)&&(Ie.clippingPlanes=Z.uniform),Mh(b,me),H.needsLights=Mp(b),H.lightsStateVersion=Ce,H.needsLights&&(Ie.ambientLightColor.value=G.state.ambient,Ie.sunLights.value=G.state.sun,Ie.sunLightShadows.value=G.state.sunShadow,Ie.directionalLights.value=G.state.directional,Ie.directionalLightShadows.value=G.state.directionalShadow,Ie.spotLights.value=G.state.spot,Ie.spotLightShadows.value=G.state.spotShadow,Ie.rectAreaLights.value=G.state.rectArea,Ie.ltc_1.value=G.state.rectAreaLTC1,Ie.ltc_2.value=G.state.rectAreaLTC2,Ie.pointLights.value=G.state.point,Ie.pointLightShadows.value=G.state.pointShadow,Ie.hemisphereLights.value=G.state.hemi,Ie.sunShadowMatrix.value=G.state.sunShadowMatrix,Ie.sunShadowCascade.value=G.state.sunShadowCascade,Ie.directionalShadowMatrix.value=G.state.directionalShadowMatrix,Ie.spotLightMatrix.value=G.state.spotLightMatrix,Ie.spotLightMap.value=G.state.spotLightMap,Ie.pointShadowMatrix.value=G.state.pointShadowMatrix),H.numLightProbeGrids=_h(S.state.lightProbeGridArray),H.currentProgram=rt,H.uniformsList=null,rt}function xp(b,L,V,H,G){let pe=ze.get(b),Ce=pe.currentProgram.id+","+H+","+G,me=pe.programVariants.get(Ce);return me===void 0?(me=pr(b,L,V),pe.programVariants.set(Ce,me)):(pe.currentProgram=me,pe.uniformsList=null,pe.outputColorSpace=H,pe.toneMapping=G),me}function bh(b){if(b.uniformsList===null){let L=b.currentProgram.getUniforms();b.uniformsList=Zs.seqWithValue(L.seq,b.uniforms)}return b.uniformsList}function Mh(b,L){let V=ze.get(b);V.outputColorSpace=L.outputColorSpace,V.batching=L.batching,V.batchingColor=L.batchingColor,V.instancing=L.instancing,V.instancingColor=L.instancingColor,V.instancingMorph=L.instancingMorph,V.skinning=L.skinning,V.morphTargets=L.morphTargets,V.morphNormals=L.morphNormals,V.morphColors=L.morphColors,V.morphTargetsCount=L.morphTargetsCount,V.numClippingPlanes=L.numClippingPlanes,V.numIntersection=L.numClipIntersection,V.vertexAlphas=L.vertexAlphas,V.vertexTangents=L.vertexTangents,V.toneMapping=L.toneMapping}function _p(b,L,V,H,G){L.isScene!==!0&&(L=tt),We.resetTextureUnits();let pe=L.fog,Ce=H.isMeshStandardMaterial||H.isMeshLambertMaterial||H.isMeshPhongMaterial?L.environment:null,me=j===null?R.outputColorSpace:j.isXRRenderTarget===!0?j.texture.colorSpace:at.workingColorSpace,Se=H.isMeshStandardMaterial||H.isMeshLambertMaterial&&!H.envMap||H.isMeshPhongMaterial&&!H.envMap,De=A.get(H.envMap||Ce,Se),Ve=H.vertexColors===!0&&!!V.attributes.color&&V.attributes.color.itemSize===4,rt=!!V.attributes.tangent&&(!!H.normalMap||H.anisotropy>0),Ie=!!V.morphAttributes.position,it=!!V.morphAttributes.normal,Rt=!!V.morphAttributes.color,vt=Zn;H.toneMapped&&(j===null||j.isXRRenderTarget===!0)&&(vt=R.toneMapping);let mt=V.morphAttributes.position||V.morphAttributes.normal||V.morphAttributes.color,Wt=mt!==void 0?mt.length:0,Pe=ze.get(H),jt=S.state.lights;if(le===!0&&(Te===!0||b!==ee)){let St=b===ee&&H.id===W;Z.setState(H,b,St)}let ut=!1,Wi=!1;H.version===Pe.__version?Pe.needsLights&&Pe.lightsStateVersion!==jt.state.version||G.isBatchedMesh&&Pe.batching===!1||!G.isBatchedMesh&&Pe.batching===!0||G.isBatchedMesh&&Pe.batchingColor===!0&&G._colorsTexture===null||G.isBatchedMesh&&Pe.batchingColor===!1&&G._colorsTexture!==null||G.isInstancedMesh&&Pe.instancing===!1||!G.isInstancedMesh&&Pe.instancing===!0||G.isSkinnedMesh&&Pe.skinning===!1||!G.isSkinnedMesh&&Pe.skinning===!0||G.isInstancedMesh&&Pe.instancingColor===!0&&G.instanceColor===null||G.isInstancedMesh&&Pe.instancingColor===!1&&G.instanceColor!==null||G.isInstancedMesh&&Pe.instancingMorph===!0&&G.morphTexture===null||G.isInstancedMesh&&Pe.instancingMorph===!1&&G.morphTexture!==null||Pe.envMap!==De||H.fog===!0&&Pe.fog!==pe||Pe.numClippingPlanes!==void 0&&(Pe.numClippingPlanes!==Z.numPlanes||Pe.numIntersection!==Z.numIntersection)||Pe.vertexAlphas!==Ve||Pe.vertexTangents!==rt||Pe.morphTargets!==Ie||Pe.morphNormals!==it||Pe.morphColors!==Rt||Pe.morphTargetsCount!==Wt||Pe.numLightProbeGrids!==_h(S.state.lightProbeGridArray)?ut=!0:(Pe.outputColorSpace!==me||Pe.toneMapping!==vt)&&(Wi=!0):(ut=!0,Pe.__version=H.version);let Xt=Pe.currentProgram;(ut===!0||Wi===!0)&&(Xt=Wi===!0?xp(H,L,G,me,vt):pr(H,L,G),O&&H.isNodeMaterial&&O.onUpdateProgram(H,Xt,Pe));let Ra=!1,Mi=!1,Xi=!1,lt=Xt.getUniforms(),Ht=Pe.uniforms;if(ce.useProgram(Xt.program)&&(Ra=!0,Mi=!0,Xi=!0),H.id!==W&&(W=H.id,Mi=!0),Ra||ee!==b){ce.buffers.depth.getReversed()&&b.reversedDepth!==!0&&(b._reversedDepth=!0,b.updateProjectionMatrix()),lt.setValue(N,"projectionMatrix",b.projectionMatrix),lt.setValue(N,"viewMatrix",b.matrixWorldInverse);let Ut=lt.map.cameraPosition;Ut!==void 0&&Ut.setValue(N,qe.setFromMatrixPosition(b.matrixWorld)),pt.logarithmicDepthBuffer&&lt.setValue(N,"logDepthBufFC",2/(Math.log(b.far+1)/Math.LN2)),(H.isMeshPhongMaterial||H.isMeshToonMaterial||H.isMeshLambertMaterial||H.isMeshBasicMaterial||H.isMeshStandardMaterial||H.isShaderMaterial)&&lt.setValue(N,"isOrthographic",b.isOrthographicCamera===!0),ee!==b&&(ee=b,Mi=!0,Xi=!0)}if(Pe.needsLights&&(jt.state.sunShadowMap.length>0&&lt.setValue(N,"sunShadowMap",jt.state.sunShadowMap,We),jt.state.directionalShadowMap.length>0&&lt.setValue(N,"directionalShadowMap",jt.state.directionalShadowMap,We),jt.state.spotShadowMap.length>0&&lt.setValue(N,"spotShadowMap",jt.state.spotShadowMap,We),jt.state.pointShadowMap.length>0&&lt.setValue(N,"pointShadowMap",jt.state.pointShadowMap,We)),G.isSkinnedMesh){lt.setOptional(N,G,"bindMatrix"),lt.setOptional(N,G,"bindMatrixInverse");let St=G.skeleton;St&&(St.boneTexture===null&&St.computeBoneTexture(),lt.setValue(N,"boneTexture",St.boneTexture,We))}G.isBatchedMesh&&(lt.setOptional(N,G,"batchingTexture"),lt.setValue(N,"batchingTexture",G._matricesTexture,We),lt.setOptional(N,G,"batchingIdTexture"),lt.setValue(N,"batchingIdTexture",G._indirectTexture,We),lt.setOptional(N,G,"batchingColorTexture"),G._colorsTexture!==null&&lt.setValue(N,"batchingColorTexture",G._colorsTexture,We));let An=V.morphAttributes;if((An.position!==void 0||An.normal!==void 0||An.color!==void 0)&&C.update(G,V,Xt),(Mi||Pe.receiveShadow!==G.receiveShadow)&&(Pe.receiveShadow=G.receiveShadow,lt.setValue(N,"receiveShadow",G.receiveShadow)),(H.isMeshStandardMaterial||H.isMeshLambertMaterial||H.isMeshPhongMaterial)&&H.envMap===null&&L.environment!==null&&(Ht.envMapIntensity.value=L.environmentIntensity),Ht.dfgLUT!==void 0&&(Ht.dfgLUT.value=Mx()),Mi){if(lt.setValue(N,"toneMappingExposure",R.toneMappingExposure),Pe.needsLights&&bp(Ht,Xi),pe&&H.fog===!0&&ue.refreshFogUniforms(Ht,pe),ue.refreshMaterialUniforms(Ht,H,xe,Ue,S.state.transmissionRenderTarget[b.id]),Pe.needsLights&&Pe.numLightProbeGrids>0){let St=M,Ut=0;for(let Fn of S.state.lightProbeGridArray)Fn.texture!==null&&(St.textures[Ut]=Fn.texture,St.min[Ut]=Fn.boundingBox.min,St.max[Ut]=Fn.boundingBox.max,St.resolution[Ut]=Fn.resolution,St.intensity[Ut]=Fn.intensity,Ut++);for(let Fn in St)St[Fn].length=Ut;Ht.probesSH.value=St.textures,Ht.probesMin.value=St.min,Ht.probesMax.value=St.max,Ht.probesResolution.value=St.resolution,Ht.probesIntensity.value=St.intensity}Zs.upload(N,bh(Pe),Ht,We)}if(H.isShaderMaterial&&H.uniformsNeedUpdate===!0&&(Zs.upload(N,bh(Pe),Ht,We),H.uniformsNeedUpdate=!1),H.isSpriteMaterial&&lt.setValue(N,"center",G.center),lt.setValue(N,"modelViewMatrix",G.modelViewMatrix),lt.setValue(N,"normalMatrix",G.normalMatrix),lt.setValue(N,"modelMatrix",G.matrixWorld),H.uniformsGroups!==void 0){let St=H.uniformsGroups;for(let Ut=0,Fn=St.length;Ut<Fn;Ut++){let Eh=St[Ut];_e.update(Eh,Xt),_e.bind(Eh,Xt)}}return Xt}function bp(b,L){b.ambientLightColor.needsUpdate=L,b.sunLights.needsUpdate=L,b.sunLightShadows.needsUpdate=L,b.directionalLights.needsUpdate=L,b.directionalLightShadows.needsUpdate=L,b.pointLights.needsUpdate=L,b.pointLightShadows.needsUpdate=L,b.spotLights.needsUpdate=L,b.spotLightShadows.needsUpdate=L,b.rectAreaLights.needsUpdate=L,b.hemisphereLights.needsUpdate=L}function Mp(b){return b.isMeshLambertMaterial||b.isMeshToonMaterial||b.isMeshPhongMaterial||b.isMeshStandardMaterial||b.isShadowMaterial||b.isShaderMaterial&&b.lights===!0}this.getActiveCubeFace=function(){return X},this.getActiveMipmapLevel=function(){return B},this.getRenderTarget=function(){return j},this.setRenderTargetTextures=function(b,L,V){let H=ze.get(b);H.__autoAllocateDepthBuffer=b.resolveDepthBuffer===!1,H.__autoAllocateDepthBuffer===!1&&(H.__useRenderToTexture=!1),ze.get(b.texture).__webglTexture=L,ze.get(b.depthTexture).__webglTexture=H.__autoAllocateDepthBuffer?void 0:V,H.__hasExternalTextures=!0},this.setRenderTargetFramebuffer=function(b,L){let V=ze.get(b);V.__webglFramebuffer=L,V.__useDefaultFramebuffer=L===void 0},this.setRenderTarget=function(b,L=0,V=0){j=b,X=L,B=V;let H=null,G=!1,pe=!1;if(b){let me=ze.get(b);if(me.__useDefaultFramebuffer!==void 0){ce.bindFramebuffer(N.FRAMEBUFFER,me.__webglFramebuffer),oe.copy(b.viewport),Ee.copy(b.scissor),Ke=b.scissorTest,ce.viewport(oe),ce.scissor(Ee),ce.setScissorTest(Ke),W=-1;return}else if(me.__webglFramebuffer===void 0)We.setupRenderTarget(b);else if(me.__hasExternalTextures)We.rebindTextures(b,ze.get(b.texture).__webglTexture,ze.get(b.depthTexture).__webglTexture);else if(b.depthBuffer){let Ve=b.depthTexture;if(me.__boundDepthTexture!==Ve){if(Ve!==null&&ze.has(Ve)&&(b.width!==Ve.image.width||b.height!==Ve.image.height))throw new Error("THREE.WebGLRenderer: Attached DepthTexture is initialized to the incorrect size.");We.setupDepthRenderbuffer(b)}}let Se=b.texture;(Se.isData3DTexture||Se.isDataArrayTexture||Se.isCompressedArrayTexture)&&(pe=!0);let De=ze.get(b).__webglFramebuffer;b.isWebGLCubeRenderTarget?(Array.isArray(De[L])?H=De[L][V]:H=De[L],G=!0):b.samples>0&&We.useMultisampledRTT(b)===!1?H=ze.get(b).__webglMultisampledFramebuffer:Array.isArray(De)?H=De[V]:H=De,oe.copy(b.viewport),Ee.copy(b.scissor),Ke=b.scissorTest}else oe.copy(Be).multiplyScalar(xe).round(),Ee.copy(je).multiplyScalar(xe).round(),Ke=ot;if(V!==0&&(H=I),ce.bindFramebuffer(N.FRAMEBUFFER,H)&&ce.drawBuffers(b,H),ce.viewport(oe),ce.scissor(Ee),ce.setScissorTest(Ke),G){let me=ze.get(b.texture);N.framebufferTexture2D(N.FRAMEBUFFER,N.COLOR_ATTACHMENT0,N.TEXTURE_CUBE_MAP_POSITIVE_X+L,me.__webglTexture,V)}else if(pe){let me=L;for(let Se=0;Se<b.textures.length;Se++){let De=ze.get(b.textures[Se]);N.framebufferTextureLayer(N.FRAMEBUFFER,N.COLOR_ATTACHMENT0+Se,De.__webglTexture,V,me)}}else if(b!==null&&V!==0){let me=ze.get(b.texture);N.framebufferTexture2D(N.FRAMEBUFFER,N.COLOR_ATTACHMENT0,N.TEXTURE_2D,me.__webglTexture,V)}W=-1};function Sh(b){let L=ze.get(b);return(L.__readFormat!==b.format||L.__readType!==b.type)&&(L.__readFormat=b.format,L.__readType=b.type,L.__formatReadable=pt.textureFormatReadable(b.format),L.__typeReadable=pt.textureTypeReadable(b.type)),L}this.readRenderTargetPixels=function(b,L,V,H,G,pe,Ce,me=0){if(!(b&&b.isWebGLRenderTarget)){Fe("WebGLRenderer.readRenderTargetPixels: renderTarget is not THREE.WebGLRenderTarget.");return}let Se=ze.get(b).__webglFramebuffer;if(b.isWebGLCubeRenderTarget&&Ce!==void 0&&(Se=Se[Ce]),Array.isArray(Se)&&(Se=Se[0]),Se){let De=ce.getBoundFramebuffer(N.READ_FRAMEBUFFER);ce.bindFramebuffer(N.READ_FRAMEBUFFER,Se);try{let Ve=b.textures[me],rt=Ve.format,Ie=Ve.type;b.textures.length>1&&N.readBuffer(N.COLOR_ATTACHMENT0+me);let it=Sh(Ve);if(it.__formatReadable===!1){Fe("WebGLRenderer.readRenderTargetPixels: renderTarget is not in RGBA or implementation defined format.");return}if(it.__typeReadable===!1){Fe("WebGLRenderer.readRenderTargetPixels: renderTarget is not in UnsignedByteType or implementation defined type.");return}L>=0&&L<=b.width-H&&V>=0&&V<=b.height-G&&N.readPixels(L,V,H,G,ae.convert(rt),ae.convert(Ie),pe)}finally{ce.bindFramebuffer(N.READ_FRAMEBUFFER,De)}}},this.readRenderTargetPixelsAsync=async function(b,L,V,H,G,pe,Ce,me=0){if(!(b&&b.isWebGLRenderTarget))throw new Error("THREE.WebGLRenderer.readRenderTargetPixels: renderTarget is not THREE.WebGLRenderTarget.");let Se=ze.get(b).__webglFramebuffer;if(b.isWebGLCubeRenderTarget&&Ce!==void 0&&(Se=Se[Ce]),Array.isArray(Se)&&(Se=Se[0]),Se)if(L>=0&&L<=b.width-H&&V>=0&&V<=b.height-G){let De=ce.getBoundFramebuffer(N.READ_FRAMEBUFFER);ce.bindFramebuffer(N.READ_FRAMEBUFFER,Se);let Ve=b.textures[me],rt=Ve.format,Ie=Ve.type;b.textures.length>1&&N.readBuffer(N.COLOR_ATTACHMENT0+me);let it=Sh(Ve);if(it.__formatReadable===!1)throw new Error("THREE.WebGLRenderer.readRenderTargetPixelsAsync: renderTarget is not in RGBA or implementation defined format.");if(it.__typeReadable===!1)throw new Error("THREE.WebGLRenderer.readRenderTargetPixelsAsync: renderTarget is not in UnsignedByteType or implementation defined type.");let Rt=N.createBuffer();N.bindBuffer(N.PIXEL_PACK_BUFFER,Rt),N.bufferData(N.PIXEL_PACK_BUFFER,pe.byteLength,N.STREAM_READ),N.readPixels(L,V,H,G,ae.convert(rt),ae.convert(Ie),0),N.bindBuffer(N.PIXEL_PACK_BUFFER,null),ce.bindFramebuffer(N.READ_FRAMEBUFFER,De);let vt=N.fenceSync(N.SYNC_GPU_COMMANDS_COMPLETE,0);return N.flush(),await jd(N,vt,4),N.bindBuffer(N.PIXEL_PACK_BUFFER,Rt),N.getBufferSubData(N.PIXEL_PACK_BUFFER,0,pe),N.bindBuffer(N.PIXEL_PACK_BUFFER,null),N.deleteBuffer(Rt),N.deleteSync(vt),pe}else throw new Error("THREE.WebGLRenderer.readRenderTargetPixelsAsync: requested read bounds are out of range.")},this.copyFramebufferToTexture=function(b,L=null,V=0){let H=Math.pow(2,-V),G=Math.floor(b.image.width*H),pe=Math.floor(b.image.height*H),Ce=L!==null?L.x:0,me=L!==null?L.y:0;We.setTexture2D(b,0),ce.activeTexture(N.TEXTURE0),N.copyTexSubImage2D(N.TEXTURE_2D,V,0,0,Ce,me,G,pe),ce.unbindTexture()},this.copyTextureToTexture=function(b,L,V=null,H=null,G=0,pe=0){let Ce,me,Se,De,Ve,rt,Ie,it,Rt,vt=b.isCompressedTexture?b.mipmaps[pe]:b.image;if(V!==null)Ce=V.max.x-V.min.x,me=V.max.y-V.min.y,Se=V.isBox3?V.max.z-V.min.z:1,De=V.min.x,Ve=V.min.y,rt=V.isBox3?V.min.z:0;else{let lt=Math.pow(2,-G);Ce=Math.floor(b.width*lt),me=Math.floor(b.height*lt),b.isDataArrayTexture?Se=vt.depth:b.isData3DTexture?Se=Math.floor(vt.depth*lt):Se=1,De=0,Ve=0,rt=0}H!==null?(Ie=H.x,it=H.y,Rt=H.z):(Ie=0,it=0,Rt=0);let mt=ae.convert(L.format),Wt=ae.convert(L.type),Pe;L.isData3DTexture?(We.setTexture3D(L,0),Pe=N.TEXTURE_3D):L.isDataArrayTexture||L.isCompressedArrayTexture?(We.setTexture2DArray(L,0),Pe=N.TEXTURE_2D_ARRAY):(We.setTexture2D(L,0),Pe=N.TEXTURE_2D),ce.activeTexture(N.TEXTURE0),ce.pixelStorei(N.UNPACK_FLIP_Y_WEBGL,L.flipY),ce.pixelStorei(N.UNPACK_PREMULTIPLY_ALPHA_WEBGL,L.premultiplyAlpha),ce.pixelStorei(N.UNPACK_ALIGNMENT,L.unpackAlignment);let jt=ce.getParameter(N.UNPACK_ROW_LENGTH),ut=ce.getParameter(N.UNPACK_IMAGE_HEIGHT),Wi=ce.getParameter(N.UNPACK_SKIP_PIXELS),Xt=ce.getParameter(N.UNPACK_SKIP_ROWS),Ra=ce.getParameter(N.UNPACK_SKIP_IMAGES);ce.pixelStorei(N.UNPACK_ROW_LENGTH,vt.width),ce.pixelStorei(N.UNPACK_IMAGE_HEIGHT,vt.height),ce.pixelStorei(N.UNPACK_SKIP_PIXELS,De),ce.pixelStorei(N.UNPACK_SKIP_ROWS,Ve),ce.pixelStorei(N.UNPACK_SKIP_IMAGES,rt);let Mi=b.isDataArrayTexture||b.isData3DTexture,Xi=L.isDataArrayTexture||L.isData3DTexture;if(b.isDepthTexture){let lt=ze.get(b),Ht=ze.get(L),An=ze.get(lt.__renderTarget),St=ze.get(Ht.__renderTarget);ce.bindFramebuffer(N.READ_FRAMEBUFFER,An.__webglFramebuffer),ce.bindFramebuffer(N.DRAW_FRAMEBUFFER,St.__webglFramebuffer);for(let Ut=0;Ut<Se;Ut++)Mi&&(N.framebufferTextureLayer(N.READ_FRAMEBUFFER,N.COLOR_ATTACHMENT0,ze.get(b).__webglTexture,G,rt+Ut),N.framebufferTextureLayer(N.DRAW_FRAMEBUFFER,N.COLOR_ATTACHMENT0,ze.get(L).__webglTexture,pe,Rt+Ut)),N.blitFramebuffer(De,Ve,De+Ce,Ve+me,Ie,it,Ie+Ce,it+me,N.DEPTH_BUFFER_BIT,N.NEAREST);ce.bindFramebuffer(N.READ_FRAMEBUFFER,null),ce.bindFramebuffer(N.DRAW_FRAMEBUFFER,null)}else if(G!==0||b.isRenderTargetTexture||ze.has(b)){let lt=ze.get(b),Ht=ze.get(L);ce.bindFramebuffer(N.READ_FRAMEBUFFER,U),ce.bindFramebuffer(N.DRAW_FRAMEBUFFER,F);for(let An=0;An<Se;An++)Mi?N.framebufferTextureLayer(N.READ_FRAMEBUFFER,N.COLOR_ATTACHMENT0,lt.__webglTexture,G,rt+An):N.framebufferTexture2D(N.READ_FRAMEBUFFER,N.COLOR_ATTACHMENT0,N.TEXTURE_2D,lt.__webglTexture,G),Xi?N.framebufferTextureLayer(N.DRAW_FRAMEBUFFER,N.COLOR_ATTACHMENT0,Ht.__webglTexture,pe,Rt+An):N.framebufferTexture2D(N.DRAW_FRAMEBUFFER,N.COLOR_ATTACHMENT0,N.TEXTURE_2D,Ht.__webglTexture,pe),G!==0?N.blitFramebuffer(De,Ve,De+Ce,Ve+me,Ie,it,Ie+Ce,it+me,N.COLOR_BUFFER_BIT,N.NEAREST):Xi?N.copyTexSubImage3D(Pe,pe,Ie,it,Rt+An,De,Ve,Ce,me):N.copyTexSubImage2D(Pe,pe,Ie,it,De,Ve,Ce,me);ce.bindFramebuffer(N.READ_FRAMEBUFFER,null),ce.bindFramebuffer(N.DRAW_FRAMEBUFFER,null)}else Xi?b.isDataTexture||b.isData3DTexture?N.texSubImage3D(Pe,pe,Ie,it,Rt,Ce,me,Se,mt,Wt,vt.data):L.isCompressedArrayTexture?N.compressedTexSubImage3D(Pe,pe,Ie,it,Rt,vt.width,vt.height,Se,mt,vt.data):N.texSubImage3D(Pe,pe,Ie,it,Rt,Ce,me,Se,mt,Wt,vt):b.isDataTexture?N.texSubImage2D(N.TEXTURE_2D,pe,Ie,it,Ce,me,mt,Wt,vt.data):b.isCompressedTexture?N.compressedTexSubImage2D(N.TEXTURE_2D,pe,Ie,it,vt.width,vt.height,mt,vt.data):N.texSubImage2D(N.TEXTURE_2D,pe,Ie,it,Ce,me,mt,Wt,vt);ce.pixelStorei(N.UNPACK_ROW_LENGTH,jt),ce.pixelStorei(N.UNPACK_IMAGE_HEIGHT,ut),ce.pixelStorei(N.UNPACK_SKIP_PIXELS,Wi),ce.pixelStorei(N.UNPACK_SKIP_ROWS,Xt),ce.pixelStorei(N.UNPACK_SKIP_IMAGES,Ra),pe===0&&L.generateMipmaps===!0&&L.mipmapsAutoUpdate===!0&&N.generateMipmap(Pe),ce.unbindTexture()},this.initRenderTarget=function(b){ze.get(b).__webglFramebuffer===void 0&&We.setupRenderTarget(b)},this.initTexture=function(b){b.isCubeTexture?We.setTextureCube(b,0):b.isData3DTexture?We.setTexture3D(b,0):b.isDataArrayTexture||b.isCompressedArrayTexture?We.setTexture2DArray(b,0):We.setTexture2D(b,0),ce.unbindTexture()},this.resetState=function(){X=0,B=0,j=null,ce.reset(),ye.reset()},typeof __THREE_DEVTOOLS__<"u"&&__THREE_DEVTOOLS__.dispatchEvent(new CustomEvent("observe",{detail:this}))}get coordinateSystem(){return xn}get outputColorSpace(){return this._outputColorSpace}set outputColorSpace(e){this._outputColorSpace=e;let t=this.getContext();t.drawingBufferColorSpace=at._getDrawingBufferColorSpace(e),t.unpackColorSpace=at._getUnpackColorSpace()}};var Un=(i,e)=>new $t().setFromAxisAngle(i,e);function dt(i,e,t=0,n=1){return new Ct({color:i,roughness:e,metalness:t,side:rn,transparent:n<1,opacity:n})}var an=i=>new Zr(i.map(([e,t])=>new ne(Math.max(e,1e-4),t)),40);function Yl(i,e=7){let t=[];for(let n=0;n<i.length-1;n++){let s=i[Math.max(0,n-1)],r=i[n],a=i[n+1],o=i[Math.min(i.length-1,n+2)];for(let l=0;l<e;l++){let c=l/e,u=2*c**3-3*c*c+1,h=c**3-2*c*c+c,d=-2*c**3+3*c*c,f=c**3-c*c,g=y=>u*r[y]+h*(a[y]-s[y])/2+d*a[y]+f*(o[y]-r[y])/2;t.push([g(0),g(1)])}}return[...t,i.at(-1)]}function Ju(i){let e=Math.imul(i,2654435761)|1;return(t,n)=>(e^=e<<13,e^=e>>>17,e^=e<<5,t+(n-t)*(e&65535)/65535)}var On=class extends Vt{put(e,t,n=[0,0,0],s,r=this){let a=new ft(e,t);return a.position.set(...n),s&&a.quaternion.copy(s),a.castShadow=a.receiveShadow=!t.transparent,r.add(a),a}},Wf=[[.17,.05],[.235,.12],[.245,.24],[.185,.42],[.2,.6],[.265,.8]];function tr(i=1,e=10889736,t=4853250){let n=new On;if(n.put(an([[.28,0],[.46,.075],[.48,.09],[.46,.085],[.3,.03],[.22,.015],[0,.015]]),dt(16052198,.25)),n.put(an([[.445,.087],[.4,.071]]),dt(11739178,.3)),n.put(new Qi(.018,.58,4,10),dt(13225170,.2,1),[.34,.11,.1],Un(hs,Math.PI/2).multiply(Un(ya,.25))),i>0){let r=Yl(Wf).map(([o,l])=>[o-.018,l+.012]).filter(([,o])=>o<.1+.6*i),a=dt(e,.12);a.emissive.setHex(t),n.put(an([[0,r[0][1]],...r,[0,r.at(-1)[1]]]),a)}let s=new jr({color:15595519,specular:16777215,shininess:90,transparent:!0,opacity:i>0?.16:.26,side:rn,depthWrite:!1});return n.put(an([[0,.05],...Yl(Wf)]),s).renderOrder=5,n.put(new fi(.265,.007,8,40),dt(15255398,.25,.8),[0,.8,0],Un(hs,Math.PI/2)),n}function ju(i,e){i.put(an([[e*.6,0],[e*.97,.07],[e,.085],[e*.96,.08],[e*.62,.025],[0,.02]]),dt(16184042,.25)),i.put(an([[e*.93,.076],[e*.84,.062]]),dt(2051742,.3))}function Xf(i,e){let t=Ju(3);for(let n=0;n<12;n++)i.put(new Pi(t(.008,.02),8,6),e,[t(-.3,.3),.045,t(-.3,.3)])}function Sx(i){let e=new On,t=dt(16249834,.18);ju(e,.44),e.put(an([[.13,.03],[.17,.06],[.22,.2],[.245,.38],[.225,.38],[.2,.21],[.15,.08],[0,.07]]),t),e.put(an([[.238,.29],[.243,.33]]),dt(13211435,.3,.7)),e.put(new fi(.085,.02,10,24),t,[.3,.23,0]);let n=.09+.25*i,s=.15+(n-.08)*.24;return e.put(new nn(s,s,.012,32),dt(i>0?4860438:1969927,.5),[0,n,0]),i>0&&e.put(new fi(s*.86,.012,8,32),dt(10119740,.8),[0,n+.004,0],Un(hs,Math.PI/2)),e.put(new cn(.12,.09,.12),dt(15241120,.7),[-.3,.1,.12],Un(Zl,.5)),e}function Ex(i){let e=new On,t=[[.17,.02],[.185,.06],[.185,.62],[.16,.76],[.08,.96],[.068,1.16],[.078,1.2]];if(i>0){let s=.1+.8*i,r=t.filter(([,c])=>c<s).map(([c,u])=>[c-.012,u+.008]),a=t.find(([,c])=>c>=s)??t.at(-1),o=r.at(-1),l=Math.min(1,Math.max(0,(s-o[1])/Math.max(.01,a[1]-o[1])));r.push([o[0]+l*(a[0]-o[0]),o[1]+l*(a[1]-o[1])]),e.put(an([[0,r[0][1]],...r,[0,s]]),dt(16052424,.1))}let n=dt(4168290,.06,0,.42);return n.depthWrite=!1,e.put(an([[0,.02],...t]),n).renderOrder=5,e.put(an([[.1885,.24],[.1885,.52]]),dt(15985103,.6)),e.put(an([[.19,.33],[.19,.43]]),dt(12850716,.5)),e.put(new nn(.09,.09,.035,24),dt(12850716,.35,.4),[.33,.02,.14]),e}function Tx(i){let e=new On,t=dt(11034398,.75),n=dt(15785128,.8),s=Ju(7);ju(e,.6);let r=new Pi(.017,6,5);for(let a=0;a<i;a++){let o=a*Math.PI/2,l=c=>new P(.36*Math.cos(o+c*Math.PI/2),.15,.36*Math.sin(o+c*Math.PI/2));for(let c=0;c<=10;c++){let u=.012*Math.sin((o+c/10*(Math.PI/2))*14);e.put(new Pi(.105+u,18,12),t,l(c/10).toArray())}for(let c=0;c<26;c++){let u=s(0,2*Math.PI),h=l(s(0,1)),d=new P(h.x,0,h.z).normalize();e.put(r,n,h.addScaledVector(d,.11*Math.cos(u)).add(new P(0,.11*Math.abs(Math.sin(u)),0)).toArray())}}return i<si&&Xf(e,t),e}function wx(i){let e=new On,t=dt(14129742,.85),n=dt(7223828,.9),s=dt(16762938,.45);ju(e,.62);for(let r=0;r<i;r++){let a=new Vt;a.position.set(r%2?.185:-.185,.03,r<2?-.185:.185),a.rotation.y=[.05,-.04,-.06,.07][r];for(let o of[.06,.19])e.put(new cn(.34,.09,.34),t,[0,o,0],void 0,a);e.put(new cn(.36,.045,.36),s,[0,.125,0],void 0,a);for(let o of[-.1,0,.1])e.put(new cn(.028,.01,.29),n,[o,.236,0],void 0,a);e.add(a)}return i<si&&Xf(e,t),e}function Ax(){let i=new On;for(let[e,t,n]of[[.4,.1,1195164],[.27,.125,16250866],[.18,.14,5813480],[.085,.155,723732]])i.put(new nn(e,e,t,44),dt(n,.08),[0,t/2,0]);return i.put(new fi(.055,.014,8,20),dt(14263361,.3,.7),[0,.05,-.45],Un(hs,Math.PI/2)),i}function Rx(){let i=new On,e=dt(13198862,.14),t=dt(14212322,.25,.8);e.emissive.setHex(3806464);for(let n=0;n<33;n++){let s=n/33*2*Math.PI,r=.5+.07*Math.sin(s*3+.6),a=n===11||n===22;i.put(new Pi(a?.036:.05,16,12),a?t:e,[r*Math.cos(s)*1.15,.05,r*Math.sin(s)*.82])}i.put(new Qi(.034,.17,4,12),e,[.76,.05,.06],Un(ya,Math.PI/2));for(let n=0;n<9;n++){let s=(n-4)*.055;i.put(new Qi(.009,.24,3,6),t,[1,.025,.06+s*.55],Un(Zl,-s*1.4).multiply(Un(ya,Math.PI/2)))}return i}function Cx(){let i=new On,e=dt(16777215,.9),t=Ju(11);i.put(an([[.2,0],[.24,.03],[.13,.1],[.16,.16],[.36,.28],[.4,.42],[.37,.42],[.33,.3],[0,.24]]),dt(14855237,.28,.6));for(let n=0;n<15;n++){let s=n*2.4,r=.26*Math.sqrt(n%9/9),a=t(0,1.5),o=new P(t(-.4,.4),1,t(-.4,.4)).normalize();i.put(new cn(.12,.12,.12),e,[r*Math.cos(s),n<9?.4:.5,r*Math.sin(s)],Un(o,a))}return i}function Px(){let i=new On,e=dt(14855237,.3,.55);i.put(an(Yl([[.42,0],[.46,.08],[.2,.22],[.24,.34],[.52,.55],[.6,.95],[.55,1.35],[.4,1.52],[.22,1.6],[.2,1.86],[.28,1.92]])),e),i.put(an(Yl([[.12,1.92],[.3,2.02],[.33,2.2],[.2,2.36],[.05,2.42],[.06,2.5],[0,2.54]])),dt(16052198,.2));for(let t of[-1,1])i.put(new fi(.16,.028,10,28),e,[t*.66,1.08,0]);return i.put(new nn(.035,.035,.34,16),e,[0,.62,.66],Un(hs,Math.PI/2)),i}function nr(i,e=si){let t=Math.max(0,Math.min(si,e)),n=t/si;switch(i){case"tea":case"round":return tr(n);case"oralet":return tr(n,15759890,8007680);case"coffee":return Sx(n);case"gazoz":return Ex(n);case"simit":return Tx(t);case"toast":return wx(t);case"nazar":return Ax();case"tespih":return Rx();case"sugarBowl":return Cx();case"samovar":return Px()}}function $l(i){i.traverse(e=>{e instanceof ft&&(e.geometry.dispose(),e.material.dispose())})}var Jl=class{constructor(e,t,n){this.scene=e;this.places=t;this.animate=n}scene;places;animate;treat=null;keepsakes=new Map;rivals=[];get pickable(){return this.treat?[this.treat]:[]}get treatPoint(){return new P(...this.places.treat.p).setY(.3)}put(e,t){return e.position.set(...t.p),e.rotation.y=t.turn??0,e.scale.setScalar(t.scale??1),this.scene.add(e),this.animate(),e}remove(e){this.scene.remove(e),$l(e),this.animate()}showTreat(e,t,n){this.treat&&this.remove(this.treat),this.treat=e&&this.put(nr(e,t),this.places.treat),this.treat&&n&&this.drop(this.treat,0)}showKeepsakes(e){for(let t of e){let n=this.places.keepsakes[t];n&&!this.keepsakes.has(t)&&this.keepsakes.set(t,this.put(nr(t),n))}}serveRivals(e){this.rivals.forEach(t=>this.remove(t)),this.rivals=e.filter(t=>t>0&&this.places.rivals[t]).map((t,n)=>{let s=this.put(nr("tea"),this.places.rivals[t]);return this.drop(s,250*n),s})}clearRivals(){this.rivals.forEach(e=>this.remove(e)),this.rivals=this.places.emptyGlasses?this.places.rivals.slice(1).map(e=>this.put(tr(0),e)):[]}drop(e,t){let n=e.position.y,s=performance.now()+t;e.visible=!1,this.animate(r=>{if(!e.parent)return!1;let a=Math.min(1,(r-s)/420);return a<0?!0:(e.visible=!0,e.position.y=n+2.2*(1-a*a),a<1)})}};var Ix='"Tinos", "Times New Roman", serif',Kf='"Playfair Display", Georgia, serif',qf='"Caveat", "Bradley Hand", cursive',Le=(i,e=1)=>`rgba(${i>>16&255},${i>>8&255},${i&255},${e})`;function yn(i,e,t,n=1){let s=document.createElement("canvas");s.width=Math.round(i*n),s.height=Math.round(e*n);let r=s.getContext("2d");return r.setTransform(n,0,0,-n,0,e*n),t(r),s}function ir(i,e,t,n,s,r,a=Ix,o=700){i.save(),i.translate(t,n),i.scale(1,-1),i.font=`${o} ${s}px ${a}`,i.fillStyle=r;let l=i.measureText(e);i.fillText(e,(l.actualBoundingBoxLeft-l.actualBoundingBoxRight)/2,(l.actualBoundingBoxAscent-l.actualBoundingBoxDescent)/2),i.restore()}function Pt(i,e,t,n,s){i.fillStyle=s,i.beginPath(),i.arc(e,t,n,0,2*Math.PI),i.fill()}function ei(i,e,t,n,s,r){i.beginPath(),i.roundRect(e,t,n,s,r)}function Qu(i){let n=mr(Pa,i).hex,s=[n>>16&255,n>>8&255,n&255];return yn(1600,1150,r=>{let a=r.createImageData(1600,1150),o=2654435769,l=()=>(o^=o<<13,o^=o>>>17,o^=o<<5,(o&65535)/65535);for(let c=0,u=0;c<1150;c++){let h=.5;for(let d=0;d<1600;d++,u+=4){h=h*.6+l()*.4;let f=.7+.26*h+.14*(l()-.5);for(let g=0;g<3;g++)a.data[u+g]=s[g]*f;a.data[u+3]=255}}r.putImageData(a,0,0),r.strokeStyle=Le(14926698,.45);for(let[c,u]of[[.055,3.2],[.065,1.4]])r.lineWidth=u,ei(r,1600*c,1600*c,1600-2*1600*c,1150-2*1600*c,56),r.stroke()})}function sr(i){let n=mr(Ia,i),s=(r,a)=>r+Math.random()*(a-r);return yn(1024,256,r=>{r.fillStyle=Le(n.hex),r.fillRect(0,0,1024,256);for(let a=0;a<420;a++){let o=s(-10,266),l=s(1,7),c=s(0,2*Math.PI),u=1+Math.floor(Math.random()*3);r.strokeStyle=Math.random()<.5?Le(n.dark,s(.08,.35)):Le(n.light,s(.06,.28)),r.lineWidth=s(.6,3.2),r.beginPath();for(let h=0;h<=1024;h+=16)r.lineTo(h,o+l*Math.sin(h/1024*2*Math.PI*u+c));r.stroke()}})}function Yf(i){return yn(640,150,e=>{let t=e.createLinearGradient(0,0,0,150);t.addColorStop(0,Le(12159540)),t.addColorStop(.55,Le(15783050)),t.addColorStop(1,Le(12159540)),e.fillStyle=t,e.fillRect(0,0,640,150),e.strokeStyle=Le(6044940),e.lineWidth=4,ei(e,14,14,612,122,22),e.stroke(),ir(e,i,320,75,78,Le(3810309),Kf)})}function $f(){return yn(256,128,i=>{let e=i.createLinearGradient(0,0,0,128);e.addColorStop(0,Le(3813416)),e.addColorStop(.5,Le(9208182)),e.addColorStop(1,Le(16774370)),i.fillStyle=e,i.fillRect(0,0,256,128)})}function Zf(){return yn(64,64,i=>{let e=i.createRadialGradient(32,32,0,32,32,32);e.addColorStop(0,"rgba(255,255,255,1)"),e.addColorStop(.45,"rgba(255,255,255,.45)"),e.addColorStop(1,"rgba(255,255,255,0)"),i.fillStyle=e,i.fillRect(0,0,64,64)})}var eh=900,th=1120;function jl(i,e=!1){let t=eh,n=th,s=Le(1784972),r=Le(12592427);return yn(t,n,a=>{let o=(p,x,T,M,w)=>{for(let S of e?[-3,0,3]:[0])ir(a,p,x+S,T,M*(e?1.45:1.3),w,qf)};a.fillStyle=Le(16512742),a.fillRect(0,0,t,n),a.lineWidth=2,a.strokeStyle=Le(9417948,.7),a.beginPath();for(let p=40;p<n-120;p+=66)a.moveTo(0,p),a.lineTo(t,p);a.stroke(),a.strokeStyle=Le(14248554,.75),a.beginPath(),a.moveTo(118,0),a.lineTo(118,n),a.stroke(),a.fillStyle=Le(3811868,.55);for(let p=0;p<15;p++)a.beginPath(),a.arc(39+p*59,n-25,9,0,7),a.fill();o("Yaz-Boz",t/2+40,n-78,58,r);let l=130,c=(t-l-20)/i.columns.length,u=p=>l+(p+.5)*c;a.lineCap="round";let h=(p,x,T,M,w)=>{a.strokeStyle=M,a.lineWidth=w,a.beginPath(),a.moveTo(x,p+2),a.bezierCurveTo(x+120,p-3,T-140,p+4,T,p-1),a.stroke()},d=n-160;i.columns.forEach((p,x)=>o(p,u(x),d,52,s)),h(d-42,26,t-26,s,5),a.lineWidth=4,a.beginPath();for(let p=1;p<i.columns.length;p++)a.moveTo(l+p*c+3,d+34),a.lineTo(l+p*c-3,128);a.stroke();let f=i.rows.map((p,x)=>({values:p,i:x})).slice(-17),g=Math.min(62,720/(f.length+1)),y=g/62,m=d-40-42*y;for(let{values:p,i:x}of f)o(`${x+1}.`,66,m,40*y,r),p.forEach((T,M)=>o(String(T),u(M),m,54*y,s)),m-=g;i.live?.some(p=>p)&&(o("\u015Fimdi",62,m,32*y,r),i.live.forEach((p,x)=>{p&&o(`+${p}`,u(x),m,50*y,r)})),h(122,26,t-26,s,6),h(112,40,t-40,s,4),o("=",66,66,62,r),i.totals.forEach((p,x)=>o(String(p),u(x),64,66,s));for(let p of i.winners)a.strokeStyle=r,a.lineWidth=6,a.beginPath(),a.ellipse(u(p),64,Math.min(100,c/2-6),46,0,0,7),a.stroke()},e?.8:1)}var Jf=42,hs=new P(1,0,0),Zl=new P(0,1,0),ya=new P(0,0,1),Ae=(i,e,t)=>new P(i,e,t),on=i=>new $t().setFromAxisAngle(Zl,i),Fi=i=>new $t().setFromAxisAngle(hs,i),ih=i=>new $t().setFromAxisAngle(ya,i),hn=(i,e=0)=>{let t=on(e).multiply(Fi(-Math.PI/2));return i?t:t.multiply(on(Math.PI))},Mn=(i,e)=>i+Math.random()*(e-i);function yt(i,e){return new Promise((t,n)=>{if(e.aborted)return n(e.reason);let s=()=>{clearTimeout(r),n(e.reason)},r=setTimeout(()=>{e.removeEventListener("abort",s),t()},i*1e3);e.addEventListener("abort",s,{once:!0})})}var jf=.75,rr=class{constructor(e,t,n){this.host=e;this.settings=t;this.layout=n;this.renderer=new js({antialias:!0,alpha:!0,powerPreference:"high-performance"}),this.renderer.setPixelRatio(Math.min(devicePixelRatio,this.isPhone?1.75:2)),this.renderer.shadowMap.enabled=!0,this.renderer.shadowMap.type=is,e.append(this.renderer.domElement),this.camera.position.copy(n.home),this.camera.lookAt(n.look),this.scene.environment=sh(this.renderer),this.scene.environmentIntensity=.62,this.addLights(),this.addTable(),this.paperMesh=this.addPaper(),this.kantin=new Jl(this.scene,n,s=>{s&&this.ticks.add(s),this.dirty=!0}),this.setMap(this.feltMaterial,this.texture(Qu(t.felt))),this.setMap(this.woodMaterial,this.texture(sr(t.wood),!0))}host;settings;layout;renderer;scene=new Ji;camera=new Gt(Jf,1,.5,60);feltMaterial=new Ct({roughness:1});woodMaterial=new Ct({roughness:.34});paperMaterial=new Ct({roughness:.95,color:14737632});paperMesh;flights=new Map;ticks=new Set;raycaster=new ra;plates=[];isPhone=Math.min(screen.width,screen.height)<600;kantin;dirty=!0;begin(){new ResizeObserver(()=>this.resize()).observe(this.host),this.resize(),this.renderer.setAnimationLoop(()=>this.frame(performance.now()))}texture(e,t=!1){let n=new ji(e);return n.colorSpace=Yt,n.anisotropy=Math.min(this.isPhone?8:16,this.renderer.capabilities.getMaxAnisotropy()),t&&(n.wrapS=n.wrapT=Ds),n}setMap(e,t){e.map?.dispose(),e.map=t,e.needsUpdate=!0,this.dirty=!0}addLights(){let e=new ia(16773851,2.45,0,.75,.9,0);e.position.set(-3.2,11.5,2.2),e.castShadow=!0,e.shadow.mapSize.setScalar(this.isPhone?1024:2048),e.shadow.radius=4,e.shadow.bias=-6e-4,e.shadow.normalBias=.012,e.shadow.camera.near=3,e.shadow.camera.far=25;let t=new ns(15921407,1.05);t.position.set(4,7,10),this.scene.add(e,e.target,t)}addTable(){let{half:e}=this.layout,t=nh(e.x+.1,e.z+.1,1),n=new Jr(t,16);kx(n,(e.x+.1)*2,(e.z+.1)*2);let s=new ft(n,this.feltMaterial);s.rotation.x=-Math.PI/2,s.receiveShadow=!0;let r=nh(e.x+jf,e.z+jf,1.65);r.holes.push(nh(e.x,e.z,.95));let a=.13,o=new ts(r,{depth:.75-2*a,bevelEnabled:!0,bevelThickness:a,bevelSize:a,bevelOffset:-a,bevelSegments:5,curveSegments:20}),l=o.getAttribute("position"),c=o.getAttribute("uv");for(let h=0;h<l.count;h+=3){let d=(l.getX(h)+l.getX(h+1)+l.getX(h+2))/3,f=(l.getY(h)+l.getY(h+1)+l.getY(h+2))/3,g=Math.abs(d)-e.x>Math.abs(f)-e.z;for(let y=h;y<h+3;y++){let m=g?l.getY(y):l.getX(y),p=g?l.getX(y):l.getY(y);c.setXY(y,m*.16,(p+l.getZ(y))*.42)}}let u=new ft(o,this.woodMaterial);u.rotation.x=-Math.PI/2,u.position.y=.235-.75+a,u.castShadow=u.receiveShadow=!0,this.scene.add(s,u)}addPaper(){let e=new ft(new _n(1.45,1.45*th/eh),this.paperMaterial);e.position.copy(this.layout.paper),e.quaternion.copy(hn(!0,.1)),e.receiveShadow=!0;let t=new Vt,n=(s,r,a)=>{let o=new ft(s,new Ct({color:r,roughness:.5}));o.rotation.z=-Math.PI/2,o.position.set(a,.045,0),o.castShadow=!0,t.add(o)};return n(new nn(.04,.04,.95,12),14262811,0),n(new nn(.008,.04,.14,12),15257504,.545),n(new nn(0,.014,.05,8),2236962,.6),n(new nn(.041,.041,.08,12),12603452,-.51),t.position.copy(this.layout.pencil),t.rotation.y=1.35,this.scene.add(e,t),e}makePlate(e){let t=new ft(new _n(1.9,.445),new Ct({map:this.texture(Yf(e)),roughness:.4,metalness:.15,emissive:0}));return t.receiveShadow=!0,this.scene.add(t),t}clearPlates(){for(let e of this.plates){if(!e)continue;this.scene.remove(e),e.geometry.dispose();let t=e.material;t.map?.dispose(),t.dispose()}this.plates=[]}apply(e){let t=this.settings;this.settings={...e},e.felt!==t.felt&&this.setMap(this.feltMaterial,this.texture(Qu(e.felt))),e.wood!==t.wood&&this.setMap(this.woodMaterial,this.texture(sr(e.wood),!0))}showSheet(e){this.setMap(this.paperMaterial,this.texture(jl(e,!0)))}highlightPlate(e){this.dirty=!0,this.plates.forEach((t,n)=>t?.material?.emissive.setHex(n===e?8014856:0))}resize(){let{clientWidth:e,clientHeight:t}=this.host;if(!e||!t)return;this.renderer.setSize(e,t),this.camera.aspect=e/t;let n=Math.tan(Jf*Math.PI/360);this.camera.fov=Math.atan(n*Math.max(1,this.layout.narrowest/this.camera.aspect))*360/Math.PI,this.camera.updateProjectionMatrix(),this.dirty=!0}place(e,t){this.dirty=!0,this.flights.delete(e),e.position.copy(t.p),e.quaternion.copy(t.q),e.scale.setScalar(t.s??1)}fly(e,t,n,s=0,r=0){this.flights.set(e,{from:null,to:t,start:performance.now()+s*1e3,duration:n*1e3,lift:r})}frame(e){if(!(!this.dirty&&!this.flights.size&&!this.ticks.size)){this.dirty=!1;for(let[t,n]of this.flights){if(e<n.start)continue;n.from??={p:t.position.clone(),q:t.quaternion.clone(),s:t.scale.x};let s=Math.min(1,(e-n.start)/n.duration),r=1-(1-s)**3;t.position.lerpVectors(n.from.p,n.to.p,r),t.position.y+=n.lift*4*r*(1-r),t.quaternion.slerpQuaternions(n.from.q,n.to.q,r),t.scale.setScalar(n.from.s+((n.to.s??1)-n.from.s)*r),s===1&&this.flights.delete(t)}for(let t of this.ticks)t(e)||this.ticks.delete(t);this.renderer.render(this.scene,this.camera)}}shake(e){let t=performance.now(),n=380,s=this.layout.home;this.ticks.add(r=>{let a=(r-t)/n;if(this.camera.position.copy(s),a>=1)return!1;let o=e*(1-a)**1.6,l=Math.cos(a*9*Math.PI);return this.camera.position.x+=o*.5*l,this.camera.position.y-=o*l,!0})}dotTexture;dust(e,t){this.dotTexture??=new ji(Zf());let n=new Vt,s=Array.from({length:t?46:28},()=>{let a=new Or(new Gs({map:this.dotTexture,color:15589570,transparent:!0,depthWrite:!1})),o=Mn(0,2*Math.PI);return a.position.set(e.x+Math.cos(o)*.9,.08,e.z+Math.sin(o)*.9),n.add(a),{sprite:a,speed:Ae(Math.cos(o),Mn(.1,.45),Math.sin(o)).multiplyScalar(Mn(1.2,t?3:2.2)),size:Mn(.35,.8),life:Mn(.5,1),from:a.position.clone()}});this.scene.add(n);let r=performance.now();this.ticks.add(a=>{let o=(a-r)/1e3;for(let l of s){let c=Math.min(1,o/l.life);l.sprite.position.copy(l.from).addScaledVector(l.speed,(1-Math.exp(-3.4*o))/3.4),l.sprite.scale.setScalar(l.size*(.7+c)),l.sprite.material.opacity=.2*(1-c)}return o<1?!0:(this.scene.remove(n),s.forEach(l=>l.sprite.material.dispose()),!1)})}aim(e,t){let n=this.renderer.domElement.getBoundingClientRect();return this.raycaster.setFromCamera(new ne((e-n.left)/n.width*2-1,1-(t-n.top)/n.height*2),this.camera),this.raycaster.ray}project(e){let t=e.clone().project(this.camera);return{x:(t.x+1)/2*this.host.clientWidth,y:(1-t.y)/2*this.host.clientHeight}}};function sh(i){let e=new ji($f());e.mapping=as,e.colorSpace=Yt;let t=new Js(i),n=t.fromEquirectangular(e).texture;return t.dispose(),e.dispose(),n}function nh(i,e,t){let n=new di;return n.moveTo(-i+t,-e).lineTo(i-t,-e).absarc(i-t,-e+t,t,-Math.PI/2,0,!1),n.lineTo(i,e-t).absarc(i-t,e-t,t,0,Math.PI/2,!1),n.lineTo(-i+t,e).absarc(-i+t,e-t,t,Math.PI/2,Math.PI,!1),n.lineTo(-i,-e+t).absarc(-i+t,-e+t,t,Math.PI,1.5*Math.PI,!1),n}function kx(i,e,t){let n=i.getAttribute("position"),s=i.getAttribute("uv");for(let r=0;r<n.count;r++)s.setXY(r,n.getX(r)/e+.5,n.getY(r)/t+.5)}var Ql=i=>i>=104,va=i=>Math.floor(i/13),Bi=i=>i%13+1,ar=i=>i.numbers.reduce((e,t)=>e+t,0),ep=i=>i.reduce((e,t)=>e+ar(t),0),or=class{okey;constructor(e){let t=e>>1;this.okey=va(t)*13+Bi(t)%13}isOkey(e){return!Ql(e)&&e>>1===this.okey}face(e){return Ql(e)?this.okey:e>>1}value(e){return Bi(this.face(e))}series(e){if(e.length<3)return null;let t=this.orderedRun(e)??this.sortedRun(e),n=this.group(e);return t&&n?ar(n)>ar(t)?n:t:t??n}pair(e){if(e.length!==2)return null;let t=new Set(e.filter(s=>!this.isOkey(s)).map(s=>this.face(s)));if(t.size>1)return null;let n=Bi([...t][0]??this.okey);return{kind:"cift",tiles:e,numbers:[n,n]}}group(e){let t=e.filter(s=>!this.isOkey(s)).map(s=>this.face(s));if(e.length>4||!t.length||new Set(t).size!==t.length)return null;let n=Bi(t[0]);return t.every(s=>Bi(s)===n)?{kind:"grup",tiles:e,numbers:e.map(()=>n)}:null}orderedRun(e){let t=e.findIndex(r=>!this.isOkey(r));if(t<0)return null;let n=va(this.face(e[t])),s=this.value(e[t])-t;return s<1||s+e.length-1>13||e.some((r,a)=>!this.isOkey(r)&&this.face(r)!==n*13+s+a-1)?null:{kind:"seri",tiles:e,numbers:e.map((r,a)=>s+a)}}sortedRun(e){let t=e.filter(a=>this.isOkey(a)),n=e.filter(a=>!this.isOkey(a)).sort((a,o)=>this.value(a)-this.value(o));if(!n.length)return null;let s=this.value(n[0]),r=[n[0]];for(let a of n.slice(1)){for(;s+r.length<this.value(a)&&t.length;)r.push(t.pop());if(s+r.length!==this.value(a))return null;r.push(a)}for(;t.length;)s+r.length<=13?r.push(t.pop()):r.unshift(t.pop());return this.orderedRun(r)}fits(e,t){if(e.kind==="cift")return!1;if(e.kind==="grup")return this.group([...e.tiles,t])!==null;let n=e.tiles.find(l=>!this.isOkey(l));if(n===void 0)return!1;let s=va(this.face(n))*13,r=e.numbers[0],a=e.numbers.at(-1),o=l=>this.isOkey(t)||this.face(t)===s+l-1;return a<13&&o(a+1)||r>1&&o(r-1)}target(e,t){let n=t.findIndex(s=>this.fits(s,e));return n<0?null:n}bestSeries(e){let t=e.filter(d=>!this.isOkey(d)),n=e.filter(d=>this.isOkey(d)),s=[...t,...n],r=new Map;t.forEach((d,f)=>r.set(this.face(d),[...r.get(this.face(d))??[],f]));let a=s.map(()=>[]),o=(d,f)=>{let g=f.filter(x=>!r.has(x)).length;if(g>n.length||g===f.length)return;let y=[[]],m=t.length;for(let x of f){let T=r.get(x)??[m++];y=y.flatMap(M=>T.map(w=>[...M,w]))}let p=f.map(Bi);for(let x of y){let T=x.reduce((M,w)=>M|1<<w,0);a[31-Math.clz32(T&-T)].push({mask:T,score:p.reduce((M,w)=>M+w,0)*10-g,meld:{kind:d,tiles:x.map(M=>s[M]),numbers:p}})}};for(let d=0;d<4;d++)for(let f=3;f<=5;f++)for(let g=0;g+f<=13;g++)o("seri",Array.from({length:f},(y,m)=>d*13+g+m));for(let d=0;d<13;d++)for(let f of[-1,0,1,2,3])o("grup",[0,1,2,3].filter(g=>g!==f).map(g=>g*13+d));let l=new Map,c=d=>{if(!d)return 0;let f=l.get(d);if(f)return f.score;let g=c(d&d-1),y=null;for(let m of a[31-Math.clz32(d&-d)]){if(m.mask&~d)continue;let p=m.score+c(d&~m.mask);p>g&&(g=p,y=m)}return l.set(d,{score:g,pick:y}),g},u=2**s.length-1;c(u);let h=[];for(;u;){let d=l.get(u).pick;d&&h.push(d.meld),u&=d?~d.mask:u-1}return h}bestPairs(e){let t=e.filter(a=>this.isOkey(a)),n=new Map;for(let a of e.filter(o=>!this.isOkey(o)).sort((o,l)=>o-l))n.set(this.face(a),[...n.get(this.face(a))??[],a]);let s=[],r=[];for(let a of n.values()){for(;a.length>=2;)s.push([a.shift(),a.shift()]);r.push(...a)}for(r.sort((a,o)=>this.value(o)-this.value(a)||o-a);t.length&&r.length;)s.push([r.shift(),t.pop()]);return t.length===2&&s.push(t),s.map(a=>this.pair(a)).sort((a,o)=>ar(o)-ar(a)||o.tiles[0]-a.tiles[0])}loose(e,t){let n=new Set(t.flatMap(r=>r.tiles)),s=r=>(this.isOkey(r)?1e3:this.face(r))*1e3+r;return e.filter(r=>!n.has(r)).sort((r,a)=>s(r)-s(a))}},_t=15,gi=_t*2,ds=class{slots=Array(gi).fill(null);get tiles(){return this.slots.filter(e=>e!==null)}slotOf(e){return this.slots.indexOf(e)}remove(e){let t=this.slotOf(e);t>=0&&(this.slots[t]=null)}sync(e){for(let t of this.tiles)e.includes(t)||this.remove(t);for(let t of e)this.slotOf(t)<0&&this.add(t)}add(e){let t=[...Array.from({length:_t},(r,a)=>gi-1-a),...Array.from({length:_t},(r,a)=>_t-1-a)],n=r=>(r%_t===0||this.slots[r-1]===null)&&(r%_t===_t-1||this.slots[r+1]===null),s=t.filter(r=>this.slots[r]===null);this.slots[s.find(n)??s[0]]=e}move(e,t){let n=this.slotOf(e);if(n<0||n===t)return;if(this.slots[n]=null,this.slots[t]===null){this.slots[t]=e;return}let s=Math.floor(t/_t)*_t,r=Array.from({length:_t},(l,c)=>s+c).filter(l=>this.slots[l]===null);if(!r.length){this.slots[n]=this.slots[t],this.slots[t]=e;return}let a=r.reduce((l,c)=>Math.abs(c-t)<Math.abs(l-t)?c:l),o=a<t?1:-1;for(let l=a;l!==t;l+=o)this.slots[l]=this.slots[l+o];this.slots[t]=e}arrange(e,t){for(let n of[1,0]){let s=Array(gi).fill(null),r=[0,0];if(!e.every(l=>{let c=[0,1].find(u=>r[u]+l.length<=_t);return c===void 0?!1:(l.forEach((u,h)=>{s[c*_t+r[c]+h]=u}),r[c]+=l.length+n,!0)}))continue;let o=[];for(let l of[1,0])for(let c=Math.min(r[l],_t);c<_t;c++)o.push(l*_t+c);o.length<t.length&&o.push(...s.flatMap((l,c)=>l===null&&!o.includes(c)?[c]:[])),t.forEach((l,c)=>{s[o[c]]=l}),this.slots=s;return}}get segments(){let e=[];for(let t=0;t<gi;t++){let n=this.slots[t];n!==null&&((t%_t===0||this.slots[t-1]===null)&&e.push([]),e.at(-1).push(n))}return e}series(e){return this.segments.flatMap(t=>Qf(t,3,13,n=>e.series(n),ar))}pairs(e){return this.segments.flatMap(t=>Qf(t,2,2,n=>e.pair(n),()=>1))}};function Qf(i,e,t,n,s){let r=[{score:0,melds:[]}];for(let a=1;a<=i.length;a++){let o=r[a-1];for(let l=e;l<=Math.min(t,a);l++){let c=n(i.slice(a-l,a));if(!c)continue;let u=r[a-l];u.score+s(c)>o.score&&(o={score:u.score+s(c),melds:[...u.melds,c]})}r.push(o)}return r[i.length].melds}var tp=101,Sn=class extends ms{constructor(t,n,s){super(t,n,s);this.scene=n;this.table=this.build(null);let r=0;this.every(()=>1800+Math.random()*2700,()=>{!this.isPlaying||!t.isAtTable()||this.isDealing||(this.tidy(1+Math.floor(Math.random()*3)),r=this.isMyTurn?r+3:0,r>18&&(t.talk.someone([],Ft.waiting),r=-7))})}scene;table;rules=new or(0);selected=null;isDealing=!1;series=[];pairs=[];warned="";isSending=!1;turned=new Set;lastTap={tile:-1,at:0};isWorking=!1;press=null;get rack(){return this.table.racks[0]}get seriesPoints(){return ep(this.series)}get isAssisted(){return this.state.m?.yardim??!1}get openKind(){return this.state.m?.actigi[0]??null}get canPlay(){return this.isMyTurn&&this.state.m.evre==="oyna"}get canDraw(){return this.isMyTurn&&this.state.m.evre==="cek"}get canReturn(){return this.canPlay&&this.state.m.alinan!==null}get left(){return this.rack.tiles.filter(t=>!this.rules.isOkey(t)).reduce((t,n)=>t+this.rules.value(n),0)}get workTarget(){return this.isAssisted&&this.canPlay&&this.openKind&&this.selected!==null?this.rules.target(this.selected,this.table.melds):null}get nextWork(){if(!this.isAssisted||!this.openKind||this.rack.tiles.length<2)return null;let t=new Set((this.openKind==="seri"?this.series:this.pairs).flatMap(s=>s.tiles)),n=this.rack.tiles.filter(s=>!t.has(s)&&!this.rules.isOkey(s)).sort((s,r)=>this.rules.value(r)-this.rules.value(s));for(let s of n){let r=this.rules.target(s,this.table.melds);if(r!==null)return{c:s,per:r}}return null}get canAutoWork(){return!this.isWorking&&this.canPlay&&this.nextWork!==null}isFlipped(t){return(this.isAssisted&&this.rules.isOkey(t))!==this.turned.has(t)}get flipped(){return new Set(this.rack.tiles.filter(t=>this.isFlipped(t)))}get sheet(){let t=this.state.m;if(!t)return{columns:this.names,rows:[],live:null,totals:this.names.map(()=>0),winners:[]};let n=a=>t.taraflar.map(o=>o.reduce((l,c)=>l+a[c],0)),s=t.sonuc?null:n(t.ceza),r=t.onde.map(a=>t.taraflar.findIndex(o=>o.join()===a.join()));return{columns:t.esli?["Biz","Onlar"]:this.names,rows:t.gecmis.map(n),live:s,totals:n(t.toplam).map((a,o)=>a+(s?.[o]??0)),winners:r}}prize(t){return t.m?.onde.length===1&&t.m.onde[0].includes(0)?Lh(t.m.el_sayisi):null}seat(t){this.scene.configure(t)}async move(t,n={}){if(!this.isMyTurn||this.isSending)return{};this.isSending=!0;let s=t+JSON.stringify(n),r=await this.act(t,this.warned===s?{...n,emin:!0}:n);return this.warned=r.uyari?s:"",this.isSending=!1,r.tamam||this.refresh(),r}draw(){this.canDraw&&this.move("cek")}take(){this.canDraw&&this.move("al")}giveBack(){this.move("geri")}lay(t){this.move("ac",{perler:(t==="seri"?this.series:this.pairs).map(n=>n.tiles)})}work(t=this.workTarget){this.selected!==null&&t!==null&&this.move("isle",{c:this.selected,per:t})}async autoWork(){if(!this.canAutoWork)return;this.isWorking=!0,this.selected=null,this.d.changed();let t=this.state.m.el_no;for(let n=0;n<22;n++){for(let r=0;r<40&&!this.canPlay;r++)await new Promise(a=>setTimeout(a,50));let s=this.canPlay&&this.state.m.el_no===t?this.nextWork:null;if(!s||!(await this.move("isle",s)).tamam)break;await new Promise(r=>setTimeout(r,260))}this.isWorking=!1,this.d.changed()}discard(t=this.selected){t!==null&&this.move("at",{c:t})}sort(t){if(!this.isAssisted||this.isDealing||!this.rack.tiles.length)return;let n=this.rack.tiles,s=t==="seri"?this.rules.bestSeries(n):this.rules.bestPairs(n);this.rack.arrange(s.map(r=>r.tiles),this.rules.loose(n,s)),this.d.sound.tileRow(7),this.refresh()}shift(t,n){this.rack.move(t,n),this.d.sound.tile(.55),this.refresh()}pointerDown(t,n){let s=this.isDealing?null:this.scene.pick(t,n),r=s?.kind==="rack"?this.rack.slots[s.slot]??null:null;this.press=r===null?null:{tile:r,x:t,y:n,isDrag:!1}}pointerMove(t,n){if(this.press)return!this.press.isDrag&&Math.hypot(t-this.press.x,n-this.press.y)<6?!0:this.rack.slotOf(this.press.tile)<0?!1:(this.press.isDrag=!0,this.scene.drag(this.press.tile,this.isFlipped(this.press.tile),t,n),!0);let s=this.isDealing?null:this.scene.pick(t,n);return!!s&&(s.kind!=="rack"||this.rack.slots[s.slot]!==null)}pointerUp(t,n){let s=this.press;if(this.press=null,this.scene.endDrag(),this.isDealing)return!1;let r=this.scene.pick(t,n);if(s?.isDrag)return this.rack.slotOf(s.tile)>=0&&(r?.kind==="rack"?(this.selected=null,this.shift(s.tile,r.slot)):r?.kind==="discard"&&this.canPlay?this.discard(s.tile):r?.kind==="meld"&&this.canPlay&&this.move("isle",{c:s.tile,per:r.index})),this.refresh(),!1;switch(r?.kind){case"rack":{let a=this.rack.slots[r.slot];if(a!==null){let o=performance.now(),l=this.lastTap.tile===a&&o-this.lastTap.at<350;this.lastTap={tile:l?-1:a,at:o},l&&!this.turned.delete(a)&&this.turned.add(a),this.selected=l||this.selected===a?null:a,this.d.sound.tile(.3),this.refresh()}else if(this.selected!==null){let o=this.selected;this.selected=null,this.shift(o,r.slot)}break}case"stock":this.draw();break;case"take":this.take();break;case"discard":this.discard();break;case"meld":this.work(r.index);break;case"treat":this.desk.nibble();break;case"yazboz":return!0}return!1}pointerCancel(){this.press=null,this.scene.endDrag(),this.refresh()}reveal(t,n){if(t===n)return;this.scene.swap(t,n);let s=a=>a===t?n:a===n?t:a,r=this.table;r.stock=r.stock.map(s),r.discards=r.discards.map(a=>a.map(s));for(let a of r.racks)a.slots=a.slots.map(s);r.indicator!==null&&(r.indicator=s(r.indicator));for(let a of r.melds)a.tiles=a.tiles.map(s)}pull(t,n){let s=this.table.racks[t];for(let r of n)s.slotOf(r)<0&&this.reveal(s.tiles.filter(a=>!n.includes(a)).at(-1)??s.tiles[0],r),s.remove(r)}async play(t,n){let{sound:s,talk:r}=this.d,a=this.table,o=t.m;this.warned="";for(let l of t.olay){switch(l.t){case"el":await this.newHand(l,t,n);break;case"cek":{let c=a.stock.at(-1);l.c!==void 0&&this.reveal(c,l.c),this.hold(l.k,a.stock.pop()),o.deste===4&&o.actigi[l.k]===null?r.say(l.k,Ft.fewTiles,{chance:.6,idle:!0}):l.k&&r.say(l.k,Ft.thinking,{chance:.14,after:.8,idle:!0}),s.tile();break}case"al":{let c=(l.k+3)%4;this.hold(l.k,a.discards[c].pop()),r.say(l.k,Ft.tookDiscard,{chance:.75,after:.2}),r.say(c,Ft.myDiscardTaken,{chance:.45,after:l.k?1.2:.5}),s.tile();break}case"geri":this.pull(l.k,[l.c]),a.discards[(l.k+3)%4].push(l.c),this.foul(l.k,"GER\u0130 KOYDU!",Ft.youReturned),s.tile();break;case"ac":await this.laid(l,t,n);break;case"isle":await this.lift(l.k,l.c,n),this.pull(l.k,[l.c]),a.melds=ec(o),s.tile();break;case"at":await this.lift(l.k,l.c,n),this.pull(l.k,[l.c]),a.discards[l.k].push(l.c),s.tile(1),l.ceza&&this.foul(l.k,l.ceza==="okey"?"OKEY ATTI!":"\u0130\u015ELEK TA\u015E!",Ft.youFouled);break;case"bitti":this.refresh(),await this.finished(l,n);break;case"tukendi":r.someone([],Ft.ranOut,{after:.3}),this.refresh(),await yt(1.2,n);break;case"elsonu":break}this.refresh()}}hold(t,n){let s=this.table.racks[t];s.sync([...s.tiles,n])}async lift(t,n,s){if(t===0)return;let r=this.table.racks[t];r.slotOf(n)<0&&this.reveal(r.tiles[Math.floor(Math.random()*r.tiles.length)],n),this.table.raised=n,this.refresh(),await yt(.35,s),this.table.raised=null}async newHand(t,n,s){let{sound:r,talk:a}=this.d;this.isDealing=!0,this.selected=null,this.turned.clear(),this.d.changed(),this.scene.highlight(null,[]),this.scene.setTints(new Map),a.someone([],Ft.handStart,{chance:.75,after:.6}),r.tileShuffle(),await this.scene.scatter(s),this.table=this.build(n.m,!0),this.rules=new or(t.gosterge);let o=this.table.racks,l=o.map(h=>h.tiles),c=Array.from({length:85},(h,d)=>l[(t.ilk+d)%4][Math.floor(d/4)]),u=o.map(()=>new ds);this.scene.sync({...this.table,stock:[...this.table.stock,...[...c].reverse(),t.gosterge],indicator:null,racks:u},{duration:.45}),r.tileRow(9),await yt(.75,s),this.table.flipped=this.flipped,this.scene.sync(this.table,{duration:.36,delays:new Map(c.map((h,d)=>[h,.15+d*.022]))});for(let h=0;h<4;h++)r.tileRow(6),await yt(.52,s);await yt(.4,s),this.isDealing=!1}async laid(t,n,s){let{sound:r,talk:a}=this.d;t.deger!==null&&(t.k===0?a.someone([],Ft.youOpened,{chance:.8,after:.9}):(a.say(t.k,t.tur==="cift"?Ft.openedPairs:Ft.opened),a.someone([t.k],Ft.othersOpened,{chance:.6,after:1.4}),this.d.toast(`${this.names[t.k]} ${t.tur==="cift"?`${t.deger} \xE7iftle`:`${t.deger} ile`} a\xE7t\u0131`))),this.pull(t.k,t.perler.flat()),this.table.melds=ec(n.m);let o=new Map(t.perler.flatMap((l,c)=>l.map((u,h)=>[u,c*.5+h*.05])));this.scene.sync(this.table,{delays:o});for(let l of t.perler)r.tileRow(l.length),await yt(.5,s)}async finished(t,n){let{sound:s,talk:r,announce:a}=this.d,o=[t.elden,t.okeyle,t.cift].filter(Boolean).length,l=t.okeyle?t.elden?"ELDEN OKEY VURDU!":"OKEY VURDU!":t.elden?"ELDEN B\u0130TT\u0130!":t.cift?"\xC7\u0130FTTEN B\u0130TT\u0130!":"B\u0130TT\u0130!";a({title:l,detail:`${this.names[t.k]}  ${-tp*2**o}`,tone:"glory"}),s.play(o?"bigWin":"win"),t.okeyle&&(s.play("bigSlam"),this.scene.jolt()),r.say(t.k,o?[...Ft.wonBig,...Ft.won]:Ft.won,{after:.6}),r.seats.filter(c=>c!==t.k).forEach((c,u)=>r.say(c,Ft.lost,{chance:.8,after:1.3+u*.8})),await yt(2.4,n)}foul(t,n,s){let{sound:r,talk:a,announce:o}=this.d;o({title:n,detail:`${this.names[t]}  +${tp} CEZA`,tone:"penalty"}),r.play("penalty"),t===0?a.someone([],s,{after:.5}):a.say(t,Ft.foul,{after:.4})}tidy(t){let n=this.table.racks[t],s=n.tiles;!s.length||this.waiting.length||(n.move(s[Math.floor(Math.random()*s.length)],Math.floor(Math.random()*gi)),this.d.sound.tile(.22),this.scene.sync(this.table))}settle(){let t=this.state.m,n=this.table;if(!t)return this.jump();if(!(n.stock.length===t.deste&&n.racks.every((r,a)=>r.tiles.length===t.adet[a])&&t.el.every(r=>this.rack.slotOf(r)>=0)&&n.discards.every((r,a)=>r.join()===t.atilan[a].join())))return this.jump();n.melds=ec(t),this.refresh(),this.showSheet()}jump(){this.d.talk.clear(),this.isDealing=!1,this.selected=null,this.press=null,this.scene.endDrag(),this.table=this.build(this.state.m),this.rules=new or(this.state.m?.gosterge??0),this.table.flipped=this.flipped,this.scene.sync(this.table,{instant:!0}),this.refresh(),this.showSheet()}build(t,n=!1){let s=new Set(t?[...t.el,...t.atilan.flat(),...t.yer.flatMap(o=>o[2]),t.gosterge]:[]),r=Array.from({length:106},(o,l)=>l).filter(o=>!s.has(o)),a=[0,1,2,3].map(o=>{let l=new ds,c=o===0?t?.el??[]:r.splice(0,t?.adet[o]??0);return o===0&&!n&&this.recall(l),l.tiles.length?l.sync(c):l.arrange([],c),l});return{stock:r,indicator:t?.gosterge??null,racks:a,discards:(t?.atilan??[[],[],[],[]]).map(o=>[...o]),melds:t?ec(t):[],raised:null,flipped:new Set}}get rackKey(){return`kiraathane:istaka:${this.state.kod}:${this.state.m?.el_no}:${this.state.m?.gosterge}`}recall(t){try{let n=JSON.parse(sessionStorage.getItem(this.rackKey)??"null");Array.isArray(n)&&n.length===gi&&n.every(s=>s===null||Number.isInteger(s)&&s>=0&&s<106)&&(t.slots=n)}catch{}}refresh(){let t=this.rack,n=this.state.m;this.selected!==null&&t.slotOf(this.selected)<0&&(this.selected=null),this.series=t.series(this.rules),this.pairs=t.pairs(this.rules),this.table.flipped=this.flipped;let s=this.table.raised;if(this.scene.sync(s===null?{...this.table,raised:this.selected}:this.table),this.scene.setTints(this.tints),this.isPlaying&&n&&!this.isDealing){let r=n.sira===0;this.scene.highlight(n.sira,r?n.evre==="cek"?n.geri_koydu?["stock"]:["stock","take"]:["discard"]:[]);try{sessionStorage.setItem(this.rackKey,JSON.stringify(t.slots))}catch{}}else this.scene.highlight(null,[]);this.d.changed()}get tints(){let t=new Map,n=this.state.m;if(!n||!this.isAssisted||this.isDealing)return t;for(let r of this.rack.tiles)this.rules.target(r,this.table.melds)!==null&&t.set(r,"playable");let s=this.openKind==="cift"||!this.openKind&&this.pairs.length>=4&&this.seriesPoints<n.baraj;for(let r of s?this.pairs:this.series)for(let a of r.tiles)t.set(a,"meld");for(let r of this.rack.tiles)this.rules.isOkey(r)&&t.set(r,"okey");return t}shown="";showSheet(){let t=JSON.stringify(this.sheet);t!==this.shown&&(this.shown=t,this.scene.showSheet(this.sheet))}},ec=i=>i.yer.map(([e,t,n,s])=>({owner:e,kind:t,tiles:[...n],numbers:s}));function np(i,e){let t=[];if(e.biten){let n=[i.elden&&"elden",i.okeyle&&"okey vurarak",e.cift&&"\xE7iftten"].filter(Boolean).join(", ");t.push(`${n?`${n} bitti`:"bitti"} ${e.taban}`)}else t.push(`${e.acti?e.cift?"\xE7iftten a\xE7t\u0131, elinde":"elinde":"a\xE7amad\u0131"} ${e.taban}`);return e.okey&&t.push(`elde okey +${e.okey}`),e.ceza&&t.push(`ceza +${e.ceza}`),t.join(" \xB7 ")}var xa=new P;function En(i,e,t,n,s,r){let a=2*Math.PI*s/4,o=Math.max(r-2*s,0),l=Math.PI/4;xa.copy(e),xa[n]=0,xa.normalize();let c=.5*a/(a+o),u=1-xa.angleTo(i)/l;return Math.sign(xa[t])===1?u*c:o/(a+o)+c+c*(1-u)}var tc=class i extends cn{constructor(e=1,t=1,n=1,s=2,r=.1){let a=s*2+1;if(r=Math.min(e/2,t/2,n/2,r),super(1,1,1,a,a,a),this.type="RoundedBoxGeometry",this.parameters={width:e,height:t,depth:n,segments:s,radius:r},a===1)return;let o=this.toNonIndexed();this.index=null,this.attributes.position=o.attributes.position,this.attributes.normal=o.attributes.normal,this.attributes.uv=o.attributes.uv;let l=new P,c=new P,u=new P(e,t,n).divideScalar(2).subScalar(r),h=this.attributes.position.array,d=this.attributes.normal.array,f=this.attributes.uv.array,g=h.length/6,y=new P,m=.5/a;for(let p=0,x=0;p<h.length;p+=3,x+=2)switch(l.fromArray(h,p),c.copy(l),c.x-=Math.sign(c.x)*m,c.y-=Math.sign(c.y)*m,c.z-=Math.sign(c.z)*m,c.normalize(),h[p+0]=u.x*Math.sign(l.x)+c.x*r,h[p+1]=u.y*Math.sign(l.y)+c.y*r,h[p+2]=u.z*Math.sign(l.z)+c.z*r,d[p+0]=c.x,d[p+1]=c.y,d[p+2]=c.z,Math.floor(p/g)){case 0:y.set(1,0,0),f[x+0]=En(y,c,"z","y",r,n),f[x+1]=1-En(y,c,"y","z",r,t);break;case 1:y.set(-1,0,0),f[x+0]=1-En(y,c,"z","y",r,n),f[x+1]=1-En(y,c,"y","z",r,t);break;case 2:y.set(0,1,0),f[x+0]=1-En(y,c,"x","z",r,e),f[x+1]=En(y,c,"z","x",r,n);break;case 3:y.set(0,-1,0),f[x+0]=1-En(y,c,"x","z",r,e),f[x+1]=1-En(y,c,"z","x",r,n);break;case 4:y.set(0,0,1),f[x+0]=1-En(y,c,"x","y",r,e),f[x+1]=1-En(y,c,"y","x",r,t);break;case 5:y.set(0,0,-1),f[x+0]=En(y,c,"x","y",r,e),f[x+1]=1-En(y,c,"y","x",r,t);break}}static fromJSON(e){return new i(e.width,e.height,e.depth,e.segments,e.radius)}};var lr=Array.from({length:52},(i,e)=>({id:e,suit:Math.floor(e/13),rank:e%13+1})),rh=i=>i===1||i===2,ah=i=>({1:"A",11:"J",12:"Q",13:"K"})[i]??String(i);var uh=640,hh=896,Dt=uh,bt=hh,oh=Le(12850716),Lx=Le(1381658),ti=Le(14723374),Nx=Le(9067026),lh=Le(2051742),zi=Le(16776694);function Hi(i,e,t,n,s,r,a=!1){i.save(),i.translate(t,n),a&&i.rotate(Math.PI),i.scale(s,s),i.fillStyle=r;let o=()=>{i.beginPath(),i.moveTo(-.18,-.5),i.bezierCurveTo(-.09,-.44,-.07,-.34,-.06,-.1),i.lineTo(.06,-.1),i.bezierCurveTo(.07,-.34,.09,-.44,.18,-.5),i.fill()};if(i.beginPath(),e===2)i.moveTo(0,-.5),i.bezierCurveTo(-.1,-.28,-.48,-.08,-.48,.2),i.bezierCurveTo(-.48,.56,-.08,.58,0,.27),i.bezierCurveTo(.08,.58,.48,.56,.48,.2),i.bezierCurveTo(.48,-.08,.1,-.28,0,-.5),i.fill();else if(e===1)i.moveTo(0,.52),i.quadraticCurveTo(-.16,.22,-.39,0),i.quadraticCurveTo(-.16,-.22,0,-.52),i.quadraticCurveTo(.16,-.22,.39,0),i.quadraticCurveTo(.16,.22,0,.52),i.fill();else if(e===3)i.moveTo(0,.52),i.bezierCurveTo(-.1,.28,-.47,.14,-.47,-.1),i.bezierCurveTo(-.47,-.42,-.12,-.42,0,-.24),i.bezierCurveTo(.12,-.42,.47,-.42,.47,-.1),i.bezierCurveTo(.47,.14,.1,.28,0,.52),i.fill(),o();else{for(let[l,c]of[[0,.27],[-.25,-.09],[.25,-.09]])Pt(i,l,c,.235,r);Pt(i,0,.02,.12,r),o()}i.restore()}function Dx(i,e){if(e==="fourColor"){if(i===1)return Le(1728452);if(i===0)return Le(1343548)}return rh(i)?oh:Lx}function rp(i,e){e(),i.save(),i.translate(Dt,bt),i.rotate(Math.PI),e(),i.restore()}function ic(i,e,t=1){let n=Dx(i.suit,e),s=i.rank===10;return yn(Dt,bt,r=>{if(r.fillStyle=zi,r.fillRect(0,0,Dt,bt),r.strokeStyle=Le(12169890),r.lineWidth=5,ei(r,2.5,2.5,Dt-5,bt-5,46),r.stroke(),e==="large"){ir(r,ah(i.rank),s?232:190,bt-232,s?380:440,n),Hi(r,i.suit,Dt-235,250,380,n);return}rp(r,()=>{ir(r,ah(i.rank),74,bt-88,s?122:156,n),Hi(r,i.suit,74,bt-200,88,n)}),i.rank===1?Ox(r,i.suit,n):i.rank>10?Fx(r,i,n):Ux(r,i,n)},t)}function Ux(i,e,t){let n=.3333333333333333,s=[[0,0],[2,0],[0,1],[2,1]],r=[[0,.5],[2,.5]],a=[...s,[0,n],[2,n],[0,2*n],[2,2*n]],o={2:[[1,0],[1,1]],3:[[1,0],[1,.5],[1,1]],4:s,5:[...s,[1,.5]],6:[...s,...r],7:[...s,...r,[1,.25]],8:[...s,...r,[1,.25],[1,.75]],9:[...a,[1,.5]],10:[...a,[1,n/2],[1,1-n/2]]};for(let[l,c]of o[e.rank])Hi(i,e.suit,Dt/2+(l-1)*128,bt-150-c*(bt-300),134,t,c>.5)}function Ox(i,e,t){i.strokeStyle=ti;for(let[n,s]of[[205,7],[188,2.5]])i.lineWidth=s,i.beginPath(),i.arc(Dt/2,bt/2,n,0,2*Math.PI),i.stroke();for(let n=0;n<24;n++)Pt(i,Dt/2+Math.cos(n*Math.PI/12)*222,bt/2+Math.sin(n*Math.PI/12)*222,5,ti);Hi(i,e,Dt/2,bt/2,270,t)}function Fx(i,e,t){let r=Dt-272,a=bt-140;i.fillStyle=Le(16511446),i.fillRect(136,70,r,a),rp(i,()=>{i.save(),i.beginPath(),i.rect(136,bt/2,r,a/2),i.clip(),i.translate(Dt/2,bt/2),i.scale(1.08,1.08),Bx(i,e),i.restore(),Hi(i,e.suit,186,70+a-56,74,t)}),i.fillStyle=ti,i.fillRect(136,bt/2-7,r,14),i.strokeStyle=Nx,i.lineWidth=2,i.strokeRect(136,bt/2-7,r,14),i.strokeStyle=lh,i.lineWidth=5,i.strokeRect(136,70,r,a),i.strokeStyle=ti,i.lineWidth=3,i.strokeRect(144,78,r-16,a-16)}function Bx(i,e){let t=rh(e.suit),n=t?oh:lh,s=t?lh:oh,r=Le(2759440),a=e.rank===13,o=e.rank===12;i.lineJoin="round",i.lineCap="round";let l=(y,m,p=3)=>{i.beginPath(),m(),i.fillStyle=y,i.fill(),i.strokeStyle=r,i.lineWidth=p,i.stroke()},c=(y,m)=>l(y,()=>{m.forEach(([p,x],T)=>T?i.lineTo(p,x):i.moveTo(p,x)),i.closePath()}),u=(y,m,p,x,T,M=3)=>l(y,()=>i.ellipse(m,p,x/2,T/2,0,0,2*Math.PI),M),h=(y,m,p)=>{i.beginPath(),p(),i.strokeStyle=y,i.lineWidth=m,i.stroke()},d=y=>{y(-1),y(1)},f=a?Le(9208952):o?t?Le(13208107):Le(4860438):t?Le(11033122):Le(3021842);l(n,()=>{i.moveTo(-175,-10),i.lineTo(-165,70),i.quadraticCurveTo(-140,128,-40,142),i.lineTo(40,142),i.quadraticCurveTo(140,128,165,70),i.lineTo(175,-10),i.closePath()}),d(y=>{for(let m=0;m<3;m++){let p=y*(92+m*24);h(m===1?ti:s,9,()=>{i.moveTo(p,-10),i.lineTo(p-y*14,104-m*14)})}}),c(ti,[[-52,-10],[-40,140],[40,140],[52,-10]]);for(let y=0;y<4;y++){let m=10+y*34;c(y%2===0?s:n,[[0,m+15],[-15,m],[0,m-15],[15,m]]),d(p=>u(zi,p*31,m+14,9,9,1.5))}o?l(f,()=>{i.moveTo(-40,262),i.bezierCurveTo(-92,250,-58,170,-74,112),i.quadraticCurveTo(0,150,74,112),i.bezierCurveTo(58,170,92,250,40,262),i.closePath()}):l(f,()=>a?i.roundRect(-64,158,128,100,26):i.roundRect(-62,150,124,112,34));let g=Le(16176564);if(c(g,[[-18,128],[-18,170],[18,170],[18,128]]),a){c(zi,[[-70,124],[-44,152],[0,128],[44,152],[70,124],[0,92]]);for(let[y,m]of[[-46,130],[-22,118],[22,118],[46,130],[0,108]])u(r,y,m,6,10,1)}else o?(h(ti,8,()=>{i.moveTo(-34,142),i.quadraticCurveTo(0,108,34,142)}),u(s,0,122,16,18,2)):c(s,[[-46,144],[0,118],[46,144],[30,156],[0,138],[-30,156]]);if(u(g,0,206,88,112),a?l(f,()=>{i.moveTo(-44,206),i.bezierCurveTo(-46,150,-22,122,0,112),i.bezierCurveTo(22,122,46,150,44,206),i.quadraticCurveTo(26,184,0,192),i.quadraticCurveTo(-26,184,-44,206)}):o?d(y=>{i.fillStyle=Le(15240829,.55),i.beginPath(),i.ellipse(y*26,192,10,8,0,0,2*Math.PI),i.fill()}):h(f,5,()=>{i.moveTo(-20,184),i.quadraticCurveTo(-10,194,0,190),i.quadraticCurveTo(10,194,20,184)}),d(y=>{u(Le(16777215),y*19,214,20,12,2),Pt(i,y*19,214,5,r),h(o?r:f,4,()=>{i.moveTo(y*9,226),i.quadraticCurveTo(y*21,234,y*31,225)})}),h(Le(11565650),3,()=>{i.moveTo(2,214),i.lineTo(7,196),i.lineTo(-3,195)}),h(Le(11543851),o?6:4,()=>{i.moveTo(-11,177),i.quadraticCurveTo(0,170,11,177)}),a){c(ti,[[-60,246],[-70,312],[-36,280],[0,322],[36,280],[70,312],[60,246]]),c(s,[[-60,244],[-60,260],[60,260],[60,244]]);for(let[y,m]of[[-70,312],[0,322],[70,312]])u(s,y,m,15,15);for(let y of[-36,0,36])u(zi,y,252,10,10,2)}else o?(l(ti,()=>{i.moveTo(-52,246),i.lineTo(-56,280),i.quadraticCurveTo(-36,262,-20,288),i.quadraticCurveTo(-14,300,0,312),i.quadraticCurveTo(14,300,20,288),i.quadraticCurveTo(36,262,56,280),i.lineTo(52,246),i.quadraticCurveTo(0,262,-52,246)}),u(s,0,278,18,22),d(y=>u(zi,y*56,284,13,13)),u(zi,0,314,13,13)):(l(n,()=>{i.moveTo(-66,246),i.bezierCurveTo(-78,296,-20,312,30,302),i.bezierCurveTo(72,294,82,266,68,246),i.closePath()}),c(ti,[[-66,240],[-66,256],[68,256],[68,240]]),l(zi,()=>{i.moveTo(44,254),i.bezierCurveTo(56,300,96,318,128,306),i.bezierCurveTo(108,276,78,262,44,254)}),h(r,2,()=>{i.moveTo(46,256),i.quadraticCurveTo(78,290,118,302)}))}function dh(i,e,t,n){let s=n*Math.cos(Math.PI/4)/Math.cos(Math.PI/8);for(let r=0;r<16;r++){let a=r*Math.PI/8,o=r%2===0?n:s;i.lineTo(e+o*Math.cos(a),t+o*Math.sin(a))}i.closePath()}function _a(i,e,t=1){let n=mr(ka,e),s=Le(n.hex),r=Le(n.dark),a=(o=1)=>Le(15980976,o);return yn(Dt,bt,o=>{if(o.fillStyle=zi,o.fillRect(0,0,Dt,bt),o.save(),ei(o,34,34,Dt-68,bt-68,26),o.clip(),o.fillStyle=s,o.fillRect(0,0,Dt,bt),o.translate(Dt/2,bt/2),i==="classic"){o.strokeStyle=a(.75),o.lineWidth=3.5,o.beginPath();for(let c=-30;c<=30;c++)for(let u of[-1,1])o.moveTo(c*44-600,-600*u),o.lineTo(c*44+600,600*u);o.stroke();for(let c=-22;c<=22;c++){let u=c%2===0;for(let h=-16;h<=16;h++)Pt(o,h*44+(u?44/2:0),c*44/2,u?8:5,u?r:a())}for(let[c,u]of[[150,a()],[140,s],[130,a()],[125,s]])Pt(o,0,0,c,u);for(let c=0;c<16;c++)o.save(),o.rotate(c*Math.PI/8),o.fillStyle=a(c%2===0?1:.6),o.beginPath(),o.ellipse(0,73,11,39,0,0,2*Math.PI),o.fill(),o.restore();for(let[c,u]of[[40,a()],[32,s],[14,a()]])Pt(o,0,0,c,u)}else if(i==="star"){let l=(u,h,d)=>{o.beginPath(),dh(o,u,h,d)};for(let u=-4;u<=4;u++)for(let h=-3;h<=3;h++){let d=h*112,f=u*112;l(d,f,112/2),o.fillStyle=r,o.fill(),o.strokeStyle=a(),o.lineWidth=5,o.stroke(),l(d,f,112*.29),o.lineWidth=3,o.stroke(),Pt(o,d,f,9,a()),Pt(o,d+112/2,f+112/2,8,a())}}else if(i==="scales")for(let c=18;c>-20;c--)for(let u=-7;u<=7;u++){let h=(u+(c%2===0?0:.5))*52*2,d=c*52/2;for(let[f,g]of[[1,a()],[.9,r],[.66,a()],[.57,s],[.3,a()]])Pt(o,h,d,52*f,g)}else{o.strokeStyle=a(.55),o.lineWidth=3,o.strokeRect(-Dt/2+78,-bt/2+78,Dt-156,bt-156),Pt(o,0,0,168,a()),Pt(o,0,0,160,r);for(let[l,c,u]of[[3,0,76],[2,76,0],[0,0,-76],[1,-76,0]])Hi(o,l,c,u,92,a())}o.restore(),o.strokeStyle=a(),o.lineWidth=6,ei(o,50,50,Dt-100,bt-100,16),o.stroke(),o.strokeStyle=s,o.lineWidth=5,ei(o,34,34,Dt-68,bt-68,26),o.stroke()},t)}var ba=384,Ma=536,ap=[13178910,1710623,1462456,14518784].map(i=>Le(i));function op(i,e,t){for(let[n,s]of[[-4,Le(16777215,.95)],[4,Le(5982764,.55)],[0,e]])i.save(),i.translate(0,n),t(s),i.restore()}function zx(i,e,t,n,s){i.save(),i.translate(ba/2,t),i.scale(1,-1),i.font=`700 ${n}px Arial, "Liberation Sans", Helvetica, sans-serif`,i.fillStyle=s,i.letterSpacing=e.length>1?"-16px":"0px";let r=i.measureText(e);i.fillText(e,(r.actualBoundingBoxLeft-r.actualBoundingBoxRight)/2,(r.actualBoundingBoxAscent-r.actualBoundingBoxDescent)/2),i.restore()}function lp(i,e){return yn(ba,Ma,t=>{let n=t.createLinearGradient(0,0,0,Ma);if(n.addColorStop(0,Le(15721414)),n.addColorStop(.6,Le(16512225)),n.addColorStop(1,Le(16050896)),t.fillStyle=n,t.fillRect(0,0,ba,Ma),Ql(i))return Hx(t);let s=i>>1,r=ap[va(s)],a=Bi(s),o=ba/2,l=112;op(t,r,c=>zx(t,String(a),338,a>=10?272:312,c)),Pt(t,o,l-4,60,Le(16777215,.95)),Pt(t,o,l+4,60,Le(5982764,.5)),Pt(t,o,l,58,r),Pt(t,o,l,46,Le(15194552)),Hi(t,2,o,l-3,54,r)},e)}function Hx(i){let e=ba/2,t=Ma/2,n=Le(948805),s=(r,a)=>{i.beginPath(),dh(i,e,t,r),i.fillStyle=a,i.fill()};op(i,n,r=>s(150,r)),s(112,Le(16050896)),s(94,Le(13178910)),Pt(i,e,t,44,Le(16050896)),Pt(i,e,t,30,n);for(let r of[70,Ma-70])ap.forEach((a,o)=>Pt(i,e+(o-1.5)*58,r,17,a))}function cp(){return yn(240,320,i=>{i.strokeStyle="#fff",i.lineWidth=9,ei(i,8,8,224,304,34),i.stroke()})}var Tn={x:.68,y:.95,z:.22},Ta=.7,Gi=.66,cr=Tn.y*1.06,ur=.34,Vx={meld:13762508,playable:13429759,okey:16769952},up=7577195,Wx=16766541,hr=class{constructor(e,t,n,s){this.base=e;this.lean=n;this.scale=s;this.turn=on(t),this.tile=this.turn.clone().multiply(Fi(-n)),this.right=Ae(1,0,0).applyQuaternion(this.turn),this.up=Ae(0,1,0).applyQuaternion(this.tile),this.out=Ae(0,0,1).applyQuaternion(this.tile)}base;lean;scale;turn;tile;right;up;out;slot(e){let t=Math.floor(e/_t),n=(e%_t-(_t-1)/2)*Ta,s=Tn.y/2+(t===0?cr:0),r=t===0?-ur:0;return{p:this.base.clone().addScaledVector(this.right,n*this.scale).addScaledVector(this.up,s*this.scale).addScaledVector(this.out,r*this.scale),q:this.tile,s:this.scale}}},ni=[new hr(Ae(0,.55,5),0,.66,1),new hr(Ae(6.9,.24,-.95),Math.PI/2,.2,.62),new hr(Ae(0,.24,-4.15),Math.PI,.2,.62),new hr(Ae(-6.9,.24,-.95),-Math.PI/2,.2,.62)],yi=[Ae(5.75,0,1.15),Ae(4.55,0,-3.35),Ae(-4.55,0,-3.35),Ae(-5.75,0,1.15)],Sa=Ae(.15,0,-.85),Xx=Ae(1.95,0,-.85),Kx=[{origin:Ae(-3.7,0,1.72),right:Ae(1,0,0),inward:Ae(0,0,-1),width:7.4,depth:1.62,yaw:0},{origin:Ae(6.08,0,.72),right:Ae(0,0,-1),inward:Ae(-1,0,0),width:3.62,depth:2.2,yaw:Math.PI/2},{origin:Ae(-3.7,0,-3.42),right:Ae(1,0,0),inward:Ae(0,0,1),width:7.4,depth:1.62,yaw:0},{origin:Ae(-6.08,0,-2.9),right:Ae(0,0,1),inward:Ae(1,0,0),width:3.62,depth:2.2,yaw:-Math.PI/2}],Ea=(i,e)=>(i+.5)*Tn.z*e+.005,sc=class extends rr{tiles=[];placed=new Map;rackMaterial=new Ct({roughness:.3});spots=new Map;meldAreas=[];dragged=null;names="";constructor(e,t){super(e,t,{half:{x:7.6,z:4.9},home:Ae(0,10.3,10.6),look:Ae(0,0,1),narrowest:1.5,paper:Ae(-2.75,.012,-.85),pencil:Ae(-1.83,0,-.75),treat:{p:[3.05,0,-.85],turn:-.4,scale:.92},keepsakes:{nazar:{p:[-4.1,.24,5.28],scale:.6},tespih:{p:[4.3,.24,5.28],turn:.1,scale:.5},sugarBowl:{p:[-5.6,.24,5.28],scale:.62},samovar:{p:[-4.35,0,-4.6],scale:.62}},rivals:[{p:[0,0,0]},{p:[5.45,0,-4.2],turn:.4},{p:[4.35,0,-4.55],turn:1.2,scale:.9},{p:[-5.45,0,-4.2],turn:2.4}],emptyGlasses:!0}),this.setMap(this.rackMaterial,this.texture(sr(t.wood),!0)),this.addRacks(),this.addSpots(),this.addTiles(),this.kantin.clearRivals(),this.begin()}apply(e){let t=this.settings;super.apply(e),e.wood!==t.wood&&this.setMap(this.rackMaterial,this.texture(sr(e.wood),!0))}addRacks(){for(let e of ni){let n=new ts(qx(e.lean,e.base.y/e.scale),{depth:_t*Ta+.36-.06,bevelEnabled:!0,bevelThickness:.03,bevelSize:.03,bevelOffset:-.03,bevelSegments:2});n.translate(0,0,-(_t*Ta+.36-2*.03)/2);let s=n.getAttribute("position"),r=n.getAttribute("uv");for(let o=0;o<s.count;o++)r.setXY(o,s.getZ(o)*.15,(s.getX(o)+s.getY(o))*.45);let a=new ft(n,this.rackMaterial);a.quaternion.copy(e.turn).multiply(on(-Math.PI/2)),a.position.copy(e.base),a.scale.setScalar(e.scale),a.castShadow=a.receiveShadow=!0,this.scene.add(a)}}addSpots(){let e=this.texture(cp()),t=(n,s,r=.62)=>{let a=new Vs({map:e,color:up,transparent:!0,depthWrite:!1}),o=new ft(new _n(r,.82),a);o.position.copy(s).setY(.006),o.quaternion.copy(hn(!0)),this.scene.add(o),this.spots.set(n,a)};t("discard",yi[0]),t("d1",yi[1]),t("d2",yi[2]),t("take",yi[3]),t("stock",Sa.clone().add(Ae(-.55,0,0)),1.02),t("s1",Sa.clone().add(Ae(.55,0,0)),1.02)}addTiles(){let e=new tc(Tn.x,Tn.y,Tn.z,this.isPhone?2:3,.05),t=new Map;for(let n=0;n<106;n++){let s=n>>1;t.has(s)||t.set(s,this.texture(lp(n,this.isPhone?.4:.55)));let r=new Ct({map:t.get(s),roughness:.32}),a=new Ct({color:15984845,roughness:.32}),o=new ft(e,[a,a,a,a,r,a]);o.castShadow=o.receiveShadow=!0,this.tiles.push(o),this.scene.add(o)}this.sync({stock:this.tiles.map((n,s)=>s),indicator:null,racks:ni.map(()=>new ds),discards:[[],[],[],[]],melds:[],raised:null,flipped:new Set},{instant:!0})}configure(e){e.join("|")!==this.names&&(this.names=e.join("|"),this.clearPlates(),this.plates=e.map((t,n)=>{if(n===0)return null;let s=ni[n],r=this.makePlate(t);return r.position.copy(Ae(0,.62,-1).applyQuaternion(s.turn).multiplyScalar(s.scale).add(s.base)),r.quaternion.copy(s.turn).multiply(on(Math.PI)).multiply(Fi(-.04)),r}),this.dirty=!0)}stockSlot(e){let t=e%2===0?-.235:.235,n=a=>Ea(a,Gi),s,r=0;if(e<6)s=Ae(.55+t,n(Math.floor(e/2)),0);else if(e<20){let a=e-6;s=Ae(-.55+t,n(Math.floor(a/2)),0),a>=8&&(s.add(Ae(.05,.015,-.05)),r=.05)}else{let a=Math.floor((e-20)/5);s=Ae((a%9-4)*.52,n((e-20)%5),1.05+Math.floor(a/9)*.72)}return{p:s.add(Sa),q:hn(!1,r),s:Gi}}discardSlot(e,t,n){let s=(n*37%11-5)*.012;return{p:yi[e].clone().add(Ae(s,Ea(t,Gi),-s)),q:hn(!0,s*2.2),s:Gi}}placeMelds(e,t,n){let s=Kx[t],r=e.melds.map((a,o)=>({m:a,index:o})).filter(({m:a})=>a.owner===t);for(let a=.7;;a*=.95){let o=(Tn.x+.012)*a,l=Tn.y*a,c=.36*a,u=l+.1,h=0,d=0,f=0,g=[],y=[],m=(p,x)=>s.origin.clone().addScaledVector(s.right,p).addScaledVector(s.inward,x);for(let{m:p,index:x}of r){let T=p.tiles.length*o;f=Math.max(f,T),h>0&&h+T>s.width&&(h=0,d++);let M=d*u;p.tiles.forEach((v,E)=>{g.push([v,{p:m(h+(E+.5)*o,M+l/2).setY(Ea(0,a)),q:hn(!0,s.yaw),s:a}])});let w=m(h,M),S=m(h+T,M+l);y.push([x,{minX:Math.min(w.x,S.x),maxX:Math.max(w.x,S.x),minZ:Math.min(w.z,S.z),maxZ:Math.max(w.z,S.z)}]),h+=T+c}if((d+1)*u<=s.depth&&f<=s.width||a<.3){g.forEach(([p,x])=>n.set(p,x)),y.forEach(([p,x])=>{this.meldAreas[p]=x});return}}}slots(e){let t=new Map;e.stock.forEach((n,s)=>t.set(n,this.stockSlot(s))),e.indicator!==null&&t.set(e.indicator,{p:Xx.clone().setY(Ea(0,Gi)),q:hn(!0),s:Gi}),this.meldAreas=[];for(let n=0;n<4;n++){let s=ni[n];for(let r=0;r<gi;r++){let a=e.racks[n].slots[r];if(a===null)continue;let o=s.slot(r);n===0&&e.flipped.has(a)&&(o.q=s.tile.clone().multiply(on(Math.PI))),a===e.raised&&o.p.addScaledVector(s.up,.16*s.scale).addScaledVector(s.out,.2*s.scale),t.set(a,o)}e.discards[n].forEach((r,a)=>t.set(r,this.discardSlot(n,a,r))),this.placeMelds(e,n,t)}return t}swap(e,t){if(e===t)return;let n=this.tiles[e],s=this.tiles[t];[n.material,s.material]=[s.material,n.material],[this.tiles[e],this.tiles[t]]=[s,n]}sync(e,{duration:t=.34,delays:n,instant:s=!1}={}){for(let[r,a]of this.slots(e)){let o=this.tiles[r],l=this.placed.get(o);if(s){this.placed.set(o,a),this.place(o,a);continue}if(o===this.dragged||l&&l.p.distanceToSquared(a.p)<1e-8&&Math.abs(l.q.dot(a.q))>.999999&&l.s===a.s)continue;let c=l&&l.p.distanceTo(a.p)>1.6?.75:0;this.placed.set(o,a),this.fly(o,a,t,n?.get(r)??0,c)}}async scatter(e){for(let t=0;t<3;t++)this.tiles.forEach((n,s)=>{let r={p:Ae(Mn(-4.4,4.4),Ea(s%3,Gi),Mn(-2.7,1.4)),q:hn(!1,Mn(-1.5,1.5)),s:Gi};this.placed.set(n,r),this.fly(n,r,t===0?.5:.42)}),await yt(.46,e)}setTints(e){this.tiles.forEach((t,n)=>{let[s,,,,r]=t.material,a=e.get(n);r.color.setHex(a?Vx[a]:16777215),s.color.setHex(15984845),a&&s.color.multiply(r.color)}),this.dirty=!0}highlight(e,t){this.highlightPlate(e);for(let[n,s]of this.spots)s.color.setHex(t.includes(n)?Wx:up)}pick(e,t){let n=this.aim(e,t),s=ni[0],r=new P,a=new ln;for(let h of[1,0]){let d=s.slot(h*_t).p.addScaledVector(s.out,Tn.z/2);if(!n.intersectPlane(a.setFromNormalAndCoplanarPoint(s.out,d),r))continue;let f=r.sub(d),g=Math.round(f.dot(s.right)/Ta);if(Math.abs(f.dot(s.up))<=Tn.y*.53&&g>=0&&g<_t)return{kind:"rack",slot:h*_t+g}}if(this.raycaster.intersectObjects(this.kantin.pickable,!0).length)return{kind:"treat"};if(!n.intersectPlane(a.set(Ae(0,1,0),-.14),r))return null;let{x:o,z:l}=r,c=this.meldAreas.findIndex(h=>h&&o>h.minX-.08&&o<h.maxX+.08&&l>h.minZ-.08&&l<h.maxZ+.08);if(c>=0)return{kind:"meld",index:c};let u=(h,d,f,g)=>Math.abs(o-h.x)<f&&Math.abs(l-h.z+d)<g;return u(yi[0],.2,.75,.9)?{kind:"discard"}:u(yi[3],.2,.75,.9)?{kind:"take"}:u(Sa,.45,1.2,.95)?{kind:"stock"}:u(this.layout.paper,0,.8,.95)?{kind:"yazboz"}:null}drag(e,t,n,s){let r=ni[0],a=new P,o=this.tiles[e],l=new ln().setFromNormalAndCoplanarPoint(r.out,r.base.clone().addScaledVector(r.out,.55));this.dragged=o,this.aim(n,s).intersectPlane(l,a)&&this.place(o,{p:a,q:t?r.tile.clone().multiply(on(Math.PI)):r.tile,s:1})}endDrag(){this.dragged&&this.placed.delete(this.dragged),this.dragged=null}rackSide(e){let t=ni[0],n=_t*Ta/2+.62;return this.project(t.base.clone().addScaledVector(t.right,e?-n:n).addScaledVector(t.up,.95))}bubblePoint(e){return e===0?this.project(Ae(0,1.6,3.6)):this.project(ni[e].base.clone().add(e===2?Ae(3.6,1.2,0):Ae(0,1.3,-.4)))}jolt(){this.shake(.26)}screenPoint(e){switch(e.kind){case"rack":return this.project(ni[0].slot(e.slot).p.addScaledVector(ni[0].out,.11));case"meld":{let t=this.meldAreas[e.index];return this.project(Ae((t.minX+t.maxX)/2,.14,(t.minZ+t.maxZ)/2))}case"stock":return this.project(Sa.clone().setY(.14));case"discard":return this.project(yi[0].clone().setY(.14));case"take":return this.project(yi[3].clone().setY(.14));case"yazboz":return this.project(this.layout.paper);case"treat":return this.project(this.kantin.treatPoint)}}};function qx(i,e){let t=Tn.z/2+.03,n=cr+Tn.y*.72,s=(o,l)=>new ne(-Math.sin(i)*o+Math.cos(i)*l,Math.cos(i)*o+Math.sin(i)*l),r=s(.12,t+.14),a=s(n,-ur-t-.13);return new di([new ne(r.x+.05,-e),r,s(.12,t),s(-.01,t),s(-.01,-t),s(cr+.1,-t),s(cr+.1,-ur+t),s(cr-.01,-ur+t),s(cr-.01,-ur-t),s(n,-ur-t),a,new ne(a.x-.08,-e)])}var $x=i=>i%13+1,fs=class extends ms{constructor(t,n,s){super(t,n,s);this.scene=n;this.scene.prepareHands();let r=0;this.every(()=>1e3,()=>{r=this.isMyTurn&&t.isAtTable()?r+1:0,r&&r%14===0&&t.talk.someone([],Ot.waiting)})}scene;table={deck:Array.from({length:52},(t,n)=>n),pile:[],closed:0,hands:[[],[]],taken:[[],[]]};isSending=!1;get deckCount(){return this.state.m?.deste??52}get sheet(){let t=this.state.m;return t?{columns:this.names,rows:t.gecmis,live:t.simdi,totals:t.toplam.map((n,s)=>n+(t.simdi?.[s]??0)),winners:t.kazanan}:{columns:this.names,rows:[],live:null,totals:this.names.map(()=>0),winners:[]}}prize(t){return t.m?.kazanan[0]===0?kh(t.m.hedef,t.koltuklar.length,...t.m.bahsis):null}seat(t){this.scene.configure(t),this.table.hands.length!==t.length&&this.jumpTo(this.state)}point(t,n){let s=this.scene.pick(t,n);return this.scene.setHovered(s?.kind==="card"&&this.isMyTurn?s.index:-1),!!s&&(s.kind!=="card"||this.isMyTurn)}click(t,n){let s=this.scene.pick(t,n);return s?.kind==="yazboz"?!0:(s?.kind==="treat"&&this.desk.nibble(),s?.kind==="card"&&this.throwCard(s.index),!1)}async throwCard(t){let n=this.scene.humanCard(t);n===void 0||!this.isMyTurn||this.isSending||(this.isSending=!0,await this.act("at",{c:n}),this.isSending=!1)}reveal(t,n){if(t!==n){this.scene.swap(t,n);let s=a=>a===t?n:a===n?t:a,r=this.table;r.deck=r.deck.map(s),r.pile=r.pile.map(s),r.hands=r.hands.map(a=>a.map(s)),r.taken=r.taken.map(a=>a.map(s))}return n}async play(t,n){for(let s of t.olay)s.t==="el"?await this.newHand(s,t,n):s.t==="dagit"?await this.deal(s,n):s.t==="at"?await this.thrown(s,t,n):await this.handOver(s,t,n)}async newHand(t,n,s){let{sound:r,talk:a}=this.d,o=n.koltuklar.length,l=this.table;l.deck=[...l.deck,...l.pile,...l.hands.flat(),...l.taken.flat()],l.pile=[],l.hands=Array.from({length:o},()=>[]),l.taken=Array.from({length:o},()=>[]),this.scene.highlightPlate(null),r.play("shuffle"),this.greet(t.no,a.seats),await this.scene.gather(l.deck,s),this.reveal(l.deck.at(-4),t.acik),l.pile=l.deck.splice(-4).reverse(),l.closed=3,await this.scene.dealPile(l.pile,()=>{},s)}async deal(t,n){let s=this.table,r=s.hands.length,a=[];for(let o=0;o<4;o++)for(let l=0;l<r;l++){let c=(t.ilk+l)%r;c===0&&this.reveal(s.deck.at(-1),t.el[o]);let u=s.deck.pop();s.hands[c].push(u),a.push({player:c,card:u})}await this.scene.deal(a,()=>{},n)}async thrown(t,n,s){let{sound:r,talk:a}=this.d,o=this.table,l=o.hands[t.k],c=o.hands.length;this.scene.highlightPlate(t.k),l.includes(t.c)||this.reveal(l[Math.floor(Math.random()*l.length)],t.c);let u=o.hands[t.k]=o.hands[t.k].filter(y=>y!==t.c),h=o.pile.length;o.pile.push(t.c);let d=(t.k+c-1)%c,f=$x(t.c)===11;if(!t.al)return h===0&&a.say(t.k,Ot.openThrow,{chance:.3,idle:!0}),this.scene.throwCard(t.c,t.k,h,u,s);if(t.al==="normal")await this.scene.throwCard(t.c,t.k,h,u,s),await yt(.45,s),t.n>=7?(a.say(t.k,f&&Math.random()<.5?Ot.jackTake:Ot.tookBigPile,{chance:.75,after:.3}),a.someone([t.k],Ot.lostBigPile,{chance:t.k===0?.75:.45,after:1})):a.say(t.k,f?Ot.jackTake:Ot.smallTake,{chance:.4,after:.2,idle:!0});else{let y=t.al==="vale";await this.scene.slam(t.c,t.k,h,u,y,()=>{r.play(y?"bigSlam":"slam"),a.say(t.k,y?Ot.madeJackPisti:Ot.madePisti,{after:.25}),a.say(d,Ot.gotPisti,{after:t.k===0?.35:1.1}),a.someone([t.k,d],Ot.watchedPisti,{chance:.6,after:1.7})},s)}r.play("collect");let g=o.pile;o.pile=[],o.closed=0,o.taken[t.k].push(...g),await this.scene.collect(g,t.k,t.al!=="normal",s),n.evre==="oyun"&&this.showSheet(n)}async handOver(t,n,s){let{sound:r,talk:a}=this.d,o=this.table,l=n.m;if(this.scene.highlightPlate(null),t.k!==null&&o.pile.length){await yt(.5,s),r.play("collect");let u=o.pile;o.pile=[],o.taken[t.k].push(...u),await this.scene.collect(u,t.k,!1,s)}if(await yt(.4,s),n.evre==="son"){r.play(l.kazanan[0]===0?"bigWin":"win");for(let u of a.seats)a.say(u,l.kazanan.includes(u)?Ot.wonGame:Ot.lostGame,{after:u*.7});return}let c=l.sonuc.map(u=>u.toplam);for(let u of a.seats)c[u]===Math.max(...c)?a.say(u,Ot.wonHand,{chance:.7,after:.4}):c[u]===Math.min(...c)&&a.say(u,Ot.lostHand,{chance:.7,after:1.3})}greet(t,n){let{talk:s}=this.d,r=t>1?this.state.m?.toplam:void 0,a=n[Math.floor(Math.random()*n.length)];if(r&&a!==void 0&&Math.max(...r)>Math.min(...r)&&Math.random()<.5){if(r[a]===Math.max(...r))return s.say(a,Ot.ahead,{after:.8});if(r[a]===Math.min(...r))return s.say(a,Ot.behind,{after:.8})}s.someone([],Ot.handStart,{chance:.8,after:.8})}settle(){let t=this.state.m,n=this.table;if(!t)return this.jump();if(!(n.deck.length===t.deste&&n.pile.length===t.yer.length&&n.hands.every((r,a)=>r.length===t.adet[a])&&n.taken.every((r,a)=>r.length===t.alinan[a])&&t.el.every(r=>n.hands[0].includes(r))))return this.jump();this.scene.highlightPlate(t.sira),this.showSheet(this.state)}jump(){this.d.talk.clear(),this.jumpTo(this.state),this.scene.highlightPlate(this.state.m?.sira??null),this.showSheet(this.state)}jumpTo(t){let n=t.m,s=t.koltuklar.length,r=new Set([...n?.el??[],...(n?.yer??[]).filter(l=>l!==null)]),a=Array.from({length:52},(l,c)=>c).filter(l=>!r.has(l)),o=l=>a.splice(0,l);this.table={pile:(n?.yer??[]).map(l=>l??o(1)[0]),closed:(n?.yer??[]).filter(l=>l===null).length,hands:Array.from({length:s},(l,c)=>c===0?[...n?.el??[]]:o(n?.adet[c]??0)),taken:Array.from({length:s},(l,c)=>o(n?.alinan[c]??0)),deck:a},this.scene.sync(this.table)}shown="";showSheet(t){let n=this.state;this.state=t;let s=this.sheet,r=JSON.stringify(s);this.state=n,r!==this.shown&&(this.shown=r,this.scene.showSheet(s))}};var hp={Sen:{skin:11371624,sleeve:2702694,cuff:15461355,girth:1},Elif:{skin:12162429,sleeve:10363187,cuff:8394534,girth:.86},Kemal:{skin:10186580,sleeve:5066066,cuff:14408667,girth:1},Murat:{skin:10712923,sleeve:5519393,cuff:12101765,girth:1}};function dp(i){let e=hp[i]??hp.Sen,t=new Vt,n=new ft(Jx(e.girth),new Ct({color:e.skin,roughness:.52}));t.add(n);let s=(a,o,l,c,u)=>{let h=new ft(new nn(a,o,c,36),new Ct({color:u,roughness:.95,side:rn}));h.rotation.x=-Math.PI/2,h.scale.set(1,1,.82),h.position.set(0,.36,l+c/2),t.add(h)},r=e.girth<1?.88:1;return s(.47*r,.5*r,1.62,.42,e.cuff),s(.55*r,.95*r,1.9,9,e.sleeve),t.traverse(a=>{a.castShadow=!0,a.receiveShadow=!0}),t}function Zx(i){let e=[],t=[{root:[-.5,.27,-.42],angle:9,lengths:[.5,.33,.26],radius:.15},{root:[-.16,.3,-.54],angle:2,lengths:[.56,.38,.27],radius:.157},{root:[.17,.29,-.49],angle:-4,lengths:[.51,.35,.26],radius:.15},{root:[.47,.25,-.33],angle:-13,lengths:[.39,.26,.23],radius:.13}];for(let s of t){let r=s.root,a=s.radius*i,o=s.angle*Math.PI/180;s.lengths.forEach((l,c)=>{let u=[.02,-.2,-.17][c],h=[r[0]-Math.sin(o)*Math.cos(u)*l,r[1]+Math.sin(u)*l,r[2]-Math.cos(o)*Math.cos(u)*l];e.push({a:r,b:h,ra:a,rb:a*.9}),r=h,a*=.9}),e.push({a:[s.root[0]*.45,.34,1],b:s.root,ra:.25*i,rb:.185*i})}let n=(s,r,a,o)=>e.push({a:s,b:r,ra:a*i,rb:o*i});return n([-.27,.22,.62],[-.3,.22,0],.27,.22),n([.3,.22,.66],[.3,.22,0],.26,.21),n([-.28,.24,.82],[-.74,.22,.3],.25,.19),n([-.74,.22,.3],[-.95,.19,-.08],.18,.155),n([-.95,.19,-.08],[-1,.16,-.36],.152,.125),n([-.11,.35,.95],[-.13,.36,2.2],.27,.29),n([.13,.35,.95],[.13,.36,2.2],.26,.29),e}function ps(i,e,t,n){let s=10,r=.085;for(let a of n){let o=a.b[0]-a.a[0],l=a.b[1]-a.a[1],c=a.b[2]-a.a[2],u=i-a.a[0],h=e-a.a[1],d=t-a.a[2],f=Math.min(1,Math.max(0,(u*o+h*l+d*c)/(o*o+l*l+c*c))),g=Math.sqrt((u-f*o)**2+(h-f*l)**2+(d-f*c)**2)-(a.ra+(a.rb-a.ra)*f),y=Math.max(r-Math.abs(s-g),0)/r;s=Math.min(s,g)-y*y*r*.25}return s}function Jx(i){let e=Zx(i),t=.046,n=[-1.28,-.08,-1.92],s=[.98,.78,2.1],r=[0,1,2].map(g=>Math.floor((s[g]-n[g])/t)),a=(g,y,m)=>g+(r[0]+1)*(y+(r[1]+1)*m),o=new Float32Array((r[0]+1)*(r[1]+1)*(r[2]+1));for(let g=0;g<=r[2];g++)for(let y=0;y<=r[1];y++)for(let m=0;m<=r[0];m++)o[a(m,y,g)]=ps(n[0]+t*m,n[1]+t*y,n[2]+t*g,e);let l=[],c=[],u=[],h=new Int32Array(o.length).fill(-1);for(let g=0;g<r[2];g++)for(let y=0;y<r[1];y++)for(let m=0;m<r[0];m++){let p=0,x=0,T=0,M=0;for(let I=0;I<8;I++)for(let U=0;U<3;U++){if(I>>U&1)continue;let F=I|1<<U,X=o[a(m+(I&1),y+(I>>1&1),g+(I>>2))],B=o[a(m+(F&1),y+(F>>1&1),g+(F>>2))];if(X<0==B<0)continue;let j=X/(X-B);p+=(I&1)+(U===0?j:0),x+=(I>>1&1)+(U===1?j:0),T+=(I>>2)+(U===2?j:0),M++}if(!M)continue;let w=n[0]+t*(m+p/M),S=n[1]+t*(y+x/M),v=n[2]+t*(g+T/M),E=.012,k=ps(w+E,S,v,e)-ps(w-E,S,v,e),R=ps(w,S+E,v,e)-ps(w,S-E,v,e),D=ps(w,S,v+E,e)-ps(w,S,v-E,e),O=Math.hypot(k,R,D)||1;h[a(m,y,g)]=l.length/3,l.push(w,S,v),c.push(k/O,R/O,D/O)}let d=(g,y,m,p,x)=>{let T=[h[g],h[y],h[m],h[p]];T.some(M=>M<0)||(x?u.push(T[0],T[2],T[1],T[0],T[3],T[2]):u.push(T[0],T[1],T[2],T[0],T[2],T[3]))};for(let g=1;g<r[2];g++)for(let y=1;y<r[1];y++)for(let m=1;m<r[0];m++){let p=o[a(m,y,g)]<0;p!==o[a(m+1,y,g)]<0&&d(a(m,y-1,g-1),a(m,y,g-1),a(m,y,g),a(m,y-1,g),!p),p!==o[a(m,y+1,g)]<0&&d(a(m-1,y,g-1),a(m-1,y,g),a(m,y,g),a(m,y,g-1),!p),p!==o[a(m,y,g+1)]<0&&d(a(m-1,y-1,g),a(m,y-1,g),a(m,y,g),a(m-1,y,g),!p)}let f=new Nt;return f.setAttribute("position",new et(l,3)),f.setAttribute("normal",new et(c,3)),f.setIndex(u),f}var vi={w:1.25,h:1.75,t:.014},dr=i=>.012+i*(vi.t+.002),fh=(i,e)=>{let t=Math.sin((i+1)*12.9898+e*78.233)*43758.547;return(t-Math.floor(t))*2-1},rc=class extends rr{cards=[];backMaterial=new Ct({roughness:.55});hands=new Map;proxies=[];names=["Sen","Kemal"];seats=[0,Math.PI];collected=[0,0];humanHand=[];hovered=-1;textureScale;constructor(e,t){super(e,t,{half:{x:6.3,z:4.5},home:Ae(0,9.3,9.7),look:Ae(0,0,.45),narrowest:1.45,paper:Ae(2.75,.012,-.45),pencil:Ae(3.67,0,-.35),treat:{p:[3.45,0,2.05],turn:-.5},keepsakes:{nazar:{p:[-1.55,0,1.75],turn:.3,scale:.72},tespih:{p:[-3.6,0,2.05],turn:.2,scale:.8},sugarBowl:{p:[-2.5,0,1.2],scale:.9},samovar:{p:[2.75,0,-3.45],scale:.72}},rivals:[{p:[0,0,0]},{p:[3.6,0,-2.15],scale:.9},{p:[-2.45,0,-3.35],scale:.9},{p:[-3.7,0,-2.1],scale:.9}],emptyGlasses:!1}),this.textureScale=this.isPhone?.55:.75,this.addCards(),this.setMap(this.backMaterial,this.texture(_a(t.pattern,t.back,this.textureScale))),this.paintFaces(),this.begin()}addCards(){let e=jx(),t=new Ct({color:14735815,roughness:.8});for(let n of lr){let s=new ft(e,[new Ct({roughness:.55}),this.backMaterial,t]);s.castShadow=s.receiveShadow=!0,this.cards.push(s),this.scene.add(s),this.place(s,this.deckSlot(n.id))}}paintFaces(){for(let e of lr){let t=this.cards[e.id].material[0];this.setMap(t,this.texture(ic(e,this.settings.face,this.textureScale)))}}apply(e){let t=this.settings;super.apply(e),(e.pattern!==t.pattern||e.back!==t.back)&&this.setMap(this.backMaterial,this.texture(_a(e.pattern,e.back,this.textureScale))),e.face!==t.face&&this.paintFaces()}deckSlot(e){return{p:Ae(-2.75,dr(e),-.35),q:hn(!1,.06)}}pileSlot(e,t,n){return{p:Ae(.1+.2*fh(t,1),dr(e),-.35+.14*fh(t,2)),q:hn(n,.24*fh(t,3))}}isSide(e){return this.seats.length===4&&e%2===1}handSlot(e,t,n){let s=t-(n-1)/2;if(e===0)return{p:Ae(s*1.32,1.35-.04*s*s,4.35+.03*t),q:Fi(-.8).multiply(ih(-s*.055))};let r=on(this.seats[e]);return{p:Ae(s*.62,dr(t),this.isSide(e)?5:3.25).applyQuaternion(r),q:r.clone().multiply(hn(!1,-s*.05))}}collectedSlot(e,t,n){let s=on(this.seats[e]);return{p:(this.isSide(e)?Ae(2.95,dr(t),5):Ae(4.65,dr(t),3.05)).applyQuaternion(s),q:s.clone().multiply(hn(n,n?Math.PI/2:0))}}move(e,t,n,s=0,r=0){this.fly(this.cards[e],t,n,s,r)}swap(e,t){if(e===t)return;let[n,s]=[this.cards[e],this.cards[t]],[r,a]=[n.material,s.material];[r[0],a[0]]=[a[0],r[0]],[this.cards[e],this.cards[t]]=[s,n]}sync(e){this.ticks.clear(),this.camera.position.copy(this.layout.home);for(let t of this.hands.values())t.visible=!1;e.deck.forEach((t,n)=>this.place(this.cards[t],this.deckSlot(n))),e.pile.forEach((t,n)=>this.place(this.cards[t],this.pileSlot(n,t,n>=e.closed))),e.hands.forEach((t,n)=>t.forEach((s,r)=>this.place(this.cards[s],this.handSlot(n,r,t.length)))),e.taken.forEach((t,n)=>t.forEach((s,r)=>this.place(this.cards[s],this.collectedSlot(n,r,!1)))),this.collected=e.taken.map(t=>t.length),this.setHumanHand(e.hands[0]??[])}configure(e){if(!(e.join("|")===this.names.join("|")&&this.plates.length)){this.dirty=!0,this.names=e,this.seats=e.length===2?[0,Math.PI]:[0,Math.PI/2,Math.PI,-Math.PI/2],this.collected.length!==e.length&&(this.collected=e.map(()=>0));for(let t of this.hands.values())this.scene.remove(t);this.hands.clear(),this.clearPlates(),e.forEach((t,n)=>{if(n===0)return void this.plates.push(null);let s=this.makePlate(t);s.position.copy(Ae(0,.248,this.isSide(n)?6.675:4.875).applyQuaternion(on(this.seats[n]))),s.quaternion.copy(on(this.isSide(n)?this.seats[n]:0).multiply(Fi(-Math.PI/2))),this.plates.push(s)})}}async gather(e,t){this.collected=this.seats.map(()=>0),this.setHumanHand([]);for(let n of this.hands.values())n.visible=!1;e.forEach((n,s)=>this.move(n,this.deckSlot(s),.45,s*.004,.6)),await yt(.75,t);for(let n=0;n<2;n++)e.forEach((s,r)=>{let a=this.deckSlot(r),o=r%2===0;a.p.x+=o?-.72:.72,a.p.y+=.15,a.q=hn(!1,o?.16:-.04),this.move(s,a,.16)}),await yt(.18,t),e.forEach((s,r)=>this.move(s,this.deckSlot(r),.14,r*.005)),await yt(.45,t)}async dealPile(e,t,n){for(let[s,r]of e.entries())this.move(r,this.pileSlot(s,r,s===e.length-1),.34,0,.5),t(),await yt(.16,n);await yt(.25,n)}async deal(e,t,n){let s=this.seats.map(()=>0);for(let{player:r,card:a}of e)this.move(a,this.handSlot(r,s[r]++,4),.38,0,.7),t(),await yt(.085,n);await yt(.35,n),this.setHumanHand(e.filter(r=>r.player===0).map(r=>r.card))}closeRanks(e,t){e===0&&this.setHumanHand(t),t.forEach((n,s)=>this.move(n,this.handSlot(e,s,t.length),.28))}async throwCard(e,t,n,s,r){this.move(e,this.pileSlot(n,e,!0),.36,0,t===0?.35:.8),this.closeRanks(t,s),await yt(.3,r)}async collect(e,t,n,s){e.forEach((r,a)=>this.move(r,{p:Ae(.1,dr(a)+.25,-.35),q:this.cards[r].quaternion.clone()},.18)),await yt(.2,s),e.forEach((r,a)=>this.move(r,this.collectedSlot(t,this.collected[t]+a,n&&a===0),.45,Math.min(.25,a*.02),.9)),this.collected[t]+=e.length,await yt(.6,s)}async slam(e,t,n,s,r,a,o){let l=this.cards[e];this.flights.delete(l),this.closeRanks(t,s);let c=this.handOf(t),u=this.pileSlot(n,e,!0),h=on(this.seats[t]),d=(U,F,X)=>Ae(U,F,X).applyQuaternion(h),f=(U,F=0)=>h.clone().multiply(Fi(U)).multiply(ih(F)),g=d(.12,0,1.15),y=l.position.clone().add(g),m=u.p.clone().add(g),p=d(1.4,2.4,this.isSide(t)?10.5:9),x=t===0?.5:.1,T=r?2.7:2.3,M=r?.42:.34,w=(U,F,X,B=!0)=>({time:U,p:F,q:X,eases:B}),S=[w(0,p,f(.15)),w(.34,y.clone().add(Ae(0,.17,0)),f(x)),w(.42,y.clone().add(Ae(0,.15,0)),f(x)),w(.42+M,m.clone().add(d(0,T,.7)),f(.62,.12)),w(.54+M,m.clone().add(d(0,T+.12,.8)),f(.68,.12)),w(.63+M,m,f(0),!1),w(.69+M,m.clone().add(Ae(0,.09,0)),f(.03)),w(.77+M,m,f(0)),w(1.25+M,m,f(0)),w(1.75+M,p,f(.15))],v=S[1].time,E=S[5].time,k=S.at(-1).time,R=performance.now(),D=l.quaternion.clone(),O=S[0].q.clone().invert(),I=Ae(-.12,.02,-1.15);c.visible=!0,this.ticks.add(U=>{if(!c.visible)return!1;let F=Math.min(k,(U-R)/1e3),X=Math.max(1,S.findIndex(oe=>oe.time>F)<0?S.length-1:S.findIndex(oe=>oe.time>F)),B=S[X-1],j=S[X],W=Math.min(1,Math.max(0,(F-B.time)/(j.time-B.time))),ee=j.eases?W*W*(3-2*W):W*W;if(c.position.lerpVectors(B.p,j.p,ee),c.quaternion.slerpQuaternions(B.q,j.q,ee),F>=E)l.position.copy(u.p),l.quaternion.copy(u.q);else if(F>=v){l.position.copy(I).applyQuaternion(c.quaternion).add(c.position);let oe=c.quaternion.clone().multiply(O).multiply(u.q);l.quaternion.slerpQuaternions(D,oe,Math.min(1,(F-v)/.3))}return F<k}),await yt(E,o),a(),this.dust(u.p,r),this.shake(r?.3:.19),this.jolt(e,r?.34:.2),await yt(k-E+.05,o),c.visible=!1,this.place(l,u)}handOf(e){let t=this.hands.get(e);return t||(t=dp(this.names[e]),this.hands.set(e,t),this.scene.add(t)),t}prepareHands(){this.names.forEach((e,t)=>{this.handOf(t).visible=!1})}jolt(e,t){let n=performance.now(),s=lr.filter(r=>r.id!==e&&!this.flights.has(this.cards[r.id])&&!this.humanHand.includes(r.id)).map(r=>({mesh:this.cards[r.id],base:this.cards[r.id].position.y,h:t*Mn(.35,1),d:Mn(160,230)}));this.ticks.add(r=>{let a=!1;for(let o of s){if(this.flights.has(o.mesh))continue;let l=Math.min(1,(r-n)/o.d);o.mesh.position.y=o.base+o.h*4*l*(1-l),l<1&&(a=!0)}return a})}setHumanHand(e){this.humanHand=e,this.hovered=-1;for(let t of this.proxies)t.geometry.dispose();this.proxies=e.map((t,n)=>{let s=this.handSlot(0,n,e.length),r=new ft(new _n(1.32,vi.h+.12));return r.position.copy(s.p),r.quaternion.copy(s.q),r.updateMatrixWorld(),r})}setHovered(e){if(e===this.hovered)return;let t=this.hovered;this.hovered=e;for(let n of[t,e]){let s=this.humanHand[n];if(s===void 0)continue;let r=this.handSlot(0,n,this.humanHand.length);n===e&&r.p.add(Ae(0,.22,.12).applyQuaternion(r.q)),this.move(s,r,.16)}}humanCard(e){return this.humanHand[e]}pick(e,t){this.aim(e,t);let n=this.raycaster.intersectObjects([...this.proxies,this.paperMesh,...this.kantin.pickable],!0)[0];if(!n)return null;if(n.object===this.paperMesh)return{kind:"yazboz"};let s=this.proxies.indexOf(n.object);return s<0?{kind:"treat"}:{kind:"card",index:s}}bubblePoint(e){return this.project(Ae(0,.9,this.isSide(e)?5.4:4.4).applyQuaternion(on(this.seats[e]??0)))}screenPoint(e){return this.project((e==="yazboz"?this.paperMesh:this.proxies[e]).position.clone())}};function jx(){let t=vi.w/2,n=vi.h/2,s=vi.t/2,r=[];for(let[g,y,m]of[[t-.09,n-.09,0],[-t+.09,n-.09,1],[-t+.09,-n+.09,2],[t-.09,-n+.09,3]])for(let p=0;p<=6;p++){let x=(m+p/6)*Math.PI/2;r.push([g+.09*Math.cos(x),y+.09*Math.sin(x)])}let a=[],o=[],l=[],c=[],u=r.length,h=new Nt;for(let g of[1,-1]){let y=a.length/3,m=c.length;for(let[p,x]of[[0,0],...r])a.push(p,x,g*s),o.push(0,0,g),l.push(.5+g*p/vi.w,.5+x/vi.h);for(let p=0;p<u;p++){let x=y+1+p,T=y+1+(p+1)%u;c.push(...g>0?[y,x,T]:[y,T,x])}h.addGroup(m,u*3,g>0?0:1)}let d=a.length/3,f=c.length;for(let[g,y]of r)for(let m of[1,-1]){let p=Math.hypot(g,y);a.push(g,y,m*s),o.push(g/p,y/p,0),l.push(0,0)}for(let g=0;g<u;g++){let y=d+2*g,m=d+2*((g+1)%u);c.push(y,y+1,m,m,y+1,m+1)}return h.addGroup(f,u*6,2),h.setAttribute("position",new et(a,3)),h.setAttribute("normal",new et(o,3)),h.setAttribute("uv",new et(l,2)),h.setIndex(c),h}if(Math.abs(uh/hh-vi.w/vi.h)>.001)throw new Error("Kart resmi ile kart \xF6l\xE7\xFCs\xFC uyu\u015Fmuyor");var ii=2*Math.PI,Qx=new URL(".",document.currentScript?.src??location.href).href,xi=(i,e)=>i+Math.random()*(e-i);function _i(i,e,t,n,s,r){let a=Math.floor(e*44100),o=Math.floor(t*44100),l=1-Math.exp(-ii*s/44100),c=1-Math.exp(-ii*n/44100),u=0,h=0;for(let d=0;d<o&&a+d<i.length;d++){let f=d/o;u+=l*(xi(-1,1)-u),h+=c*(u-h),i[a+d]+=(u-h)*Math.min(1,f*12)*(1-f)**2.2*r}}var bi=i=>new Float32Array(Math.floor(i*44100));function e_(){let i=bi(.62);for(let e=0;e<7;e++)_i(i,.05*e,.075,900+700*e/6,4200+2600*e/6,.45+.25*e/6);return _i(i,.36,.24,500,3e3,.7),i}function t_(){let i=bi(1.35);for(let e=0;e<2;e++)for(let t=0;t<20;t++)_i(i,.17+e*.62+t*.015,.024,1200,5200+xi(-700,700),.55);return i}function fp(i){let e=bi(.75);for(let t=0;t<e.length;t++){let n=t/44100,s=Math.sin(ii*(58+95*Math.exp(-n*38))*n)*Math.exp(-n*11)*1.1+Math.sin(ii*187*n)*Math.exp(-n*24)*.45+Math.sin(ii*342*n)*Math.exp(-n*34)*.28;e[t]=s*Math.min(1,n*2500)}return _i(e,0,.085,350,5200,2.6),_i(e,.045,.2,200,1500,.6),e.map(t=>Math.tanh(t*i)*.95)}function pp(i){let t=.095*i.length,n=bi(t+1.5),s=(a,o,l,c)=>{let u=Math.floor(o*44100);for(let h=u;h<n.length;h++){let d=(h-u)/44100,f=Math.sin(ii*a*d)+.45*Math.sin(ii*a*2*d)*Math.exp(-d*4)+.22*Math.sin(ii*a*3.01*d)*Math.exp(-d*8);n[h]+=f*Math.exp(-d*l)*Math.min(1,d*400)*c}};i.forEach((a,o)=>s(a,.095*o,6,.2)),i.slice(-3).forEach(a=>s(a,t,2.6,.13)),s(i[0]/2,t,3,.16);let r=n.reduce((a,o)=>Math.max(a,Math.abs(o)),0);return r>.9?n.map(a=>a*.9/r):n}function ac(i,e,t,n,s){for(let r=Math.floor(e*44100);r<i.length;r++){let a=r/44100-e,o=0;t.forEach((l,c)=>{o+=Math.sin(ii*l*a)*Math.exp(-a*n*(1+.5*c))/(c+1)}),i[r]+=o*Math.min(1,a*3e3)*s}}function n_(){let i=bi(.8);for(let e of[0,.07,.12,.21,.27]){let t=xi(2700,3500);ac(i,e,[t,t*1.51,t*2.13],16,.16)}return i}function i_(){let i=bi(.75);for(let e=0;e<9;e++)_i(i,.03*e,.05,900+90*e,3200+260*e,.5);return ac(i,.52,[2100,3460,5120],34,.12),i}function s_(){let i=bi(.55);for(let e=0;e<11;e++)_i(i,.02+.018*e+xi(0,.01),.016,700,xi(3e3,7e3),1.2);for(let e of[.28,.41])_i(i,e,.07,300,2200,.6);return i}function r_(){let i=bi(.5);return ac(i,0,[1850,2980,4470],26,.24),ac(i,.06,[2240,3610,5300],30,.13),_i(i,0,.05,150,1400,.8),i}function a_(){let i=bi(.85);for(let[e,t,n]of[[0,233.1,.2],[.22,155.6,.55]])for(let s=Math.floor(e*44100);s<Math.min(i.length,Math.floor((e+n)*44100));s++){let r=s/44100-e,a=0;for(let o=1;o<=7;o++)a+=Math.sin(ii*t*o*r)/o;i[s]+=a*Math.min(1,r*90)*Math.min(1,(n-r)*14)*.3}return i}var mp={shuffle:t_,collect:e_,coins:n_,sip:i_,bite:s_,serve:r_,penalty:a_,slam:()=>fp(1.1),bigSlam:()=>fp(1.9),win:()=>pp([523.25,659.25,783.99,1046.5]),bigWin:()=>pp([392,523.25,659.25,783.99,1046.5,1318.5])},oc=class{constructor(e){this.volume=e}volume;context=null;gain=null;effects=new Map;clips=new Map;playing=new Set;unlock(){if(!this.context){this.context=new AudioContext,this.gain=this.context.createGain(),this.gain.gain.value=this.volume,this.gain.connect(this.context.destination);for(let e of Object.keys(mp)){let t=mp[e](),n=this.context.createBuffer(1,t.length,44100);n.getChannelData(0).set(t),this.effects.set(e,n)}}this.context.state!=="running"&&this.context.resume().catch(()=>{})}setVolume(e){this.volume=e,this.gain&&(this.gain.gain.value=e)}play(e,t=0){let n=this.effects.get(e);n&&this.start(n,{after:t})}tile(e=.8,t=0){this.loadClip(`sounds/tas${1+Math.floor(Math.random()*6)}.wav`).then(s=>{s&&this.start(s,{volume:e*xi(.8,1),rate:xi(.94,1.07),after:t})})}tileRow(e=5){for(let t=0,n=0;t<e;t++,n+=xi(.05,.11))this.tile(xi(.35,.7),n)}tileShuffle(){this.loadClip("sounds/karistirma.wav").then(e=>{e&&this.start(e)})}start(e,{volume:t=1,rate:n=1,after:s=0}={}){if(this.context?.state!=="running")return;let r=this.context.createBufferSource();r.buffer=e,r.playbackRate.value=n;let a=this.context.createGain();a.gain.value=t,r.connect(a).connect(this.gain),r.onended=()=>this.playing.delete(r),this.playing.add(r),r.start(s?this.context.currentTime+s:0)}loadClip(e){if(!this.context)return Promise.resolve(null);let t=this.clips.get(e);return t||(t=fetch(Qx+e).then(n=>n.ok?n.arrayBuffer():Promise.reject(new Error(String(n.status)))).then(n=>this.context.decodeAudioData(n)).catch(()=>null),this.clips.set(e,t)),t}playClip(e){this.start(e)}stop(){for(let e of this.playing)e.stop();this.playing.clear()}};function K(i,e={},...t){let n=document.createElement(i),{key:s,...r}=e;return Object.assign(n,r),s&&(n.dataset.key=s),n.append(...t.filter(a=>!!a)),n}var o_={menu:"M4 6h16v2.4H4zM4 10.800h16v2.400H4zM4 15.600h16V18H4z",gear:"M19.4 13a7.6 7.6 0 0 0 0-2l2.1-1.6-2-3.5-2.5 1a7.4 7.4 0 0 0-1.7-1L15 3.3h-4l-.4 2.6a7.4 7.4 0 0 0-1.7 1l-2.5-1-2 3.5L6.600 11a7.600 7.600 0 0 0 0 2l-2.200 1.600 2 3.500 2.500-1a7.400 7.400 0 0 0 1.700 1l.4 2.600h4l.4-2.600a7.400 7.400 0 0 0 1.700-1l2.500 1 2-3.500zM13 15.500a3.500 3.500 0 1 1 0-7 3.500 3.500 0 0 1 0 7z",talk:"M4 4h16a2 2 0 0 1 2 2v9a2 2 0 0 1-2 2h-8l-5 4.500V17H4a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2zm3 5v2h10V9zm0 3.200v2h7v-2z",full:"M4 4h6v2.400H6.400V10H4zM14 4h6v6h-2.400V6.400H14zM4 14h2.400v3.600H10V20H4zM17.600 14H20v6h-6v-2.400h3.600z"};function wa(i,e,t){let n=K("button",{className:"icon",title:e,onclick:t});return n.setAttribute("aria-label",e),n.innerHTML=`<svg viewBox="0 0 24 24" aria-hidden="true"><path fill-rule="evenodd" d="${o_[i]}"/></svg>`,n}var l_=()=>{let i=K("i",{className:"marka",ariaHidden:"true"});return i.innerHTML='<svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="11.500" fill="#e3b04a"/><circle cx="12" cy="12" r="9.300" fill="none" stroke="#6b400d" stroke-width="1.300"/><path fill="#5c330a" d="M8.500 6.500h7l-1.100 4.300 1.200 4.200h-7.200l1.200-4.200zM6.800 16h10.400v1.500H6.800z"/></svg>',i},fr=i=>K("span",{className:"amount"},l_(),String(i));var gp=null;function yp(i){gp??=c_();let e=gp.get(i),t=document.createElement("canvas");return t.width=e.width,t.height=e.height,t.getContext("2d").drawImage(e,0,0),t}function c_(){let t=new js({antialias:!0,alpha:!0,preserveDrawingBuffer:!0});t.setSize(300,200,!1);let n=sh(t),s=new Map;for(let{id:r}of Si){let a=new Ji,o=new Vt;if(a.environment=n,a.environmentIntensity=.7,r==="round")for(let[f,g]of[[-.52,.12],[0,-.42],[.52,.12]])o.add(tr().translateX(f).translateZ(g));else o.add(nr(r));a.add(o);for(let[f,g,y,m]of[[2.6,-3,6,4],[1.2,5,3,5]]){let p=new ns(16777215,f);p.position.set(g,y,m),a.add(p)}let{center:l,radius:c}=new qn().setFromObject(o).getBoundingSphere(new Ri),u=new Gt(26,300/200,.1,50),h=["nazar","tespih","simit","toast"].includes(r);u.position.copy(l).addScaledVector(new P(0,h?1.5:.55,1).normalize(),c*4.3),u.lookAt(l),t.render(a,u);let d=document.createElement("canvas");d.width=300,d.height=200,d.getContext("2d").drawImage(t.domElement,0,0),s.set(r,d),$l(o)}return n.dispose(),t.dispose(),t.forceContextLoss(),s}var lc=class{constructor(e,t,n,s,r,a){this.host=t;this.page=n;this.sound=s;this.settings=r;this.wallet=a;this.status.setAttribute("role","status"),this.toasts.setAttribute("role","alert"),this.offline.setAttribute("role","status"),this.purse.setAttribute("aria-label",J.kantin),this.icons.append(wa("menu",J.leave,()=>this.open("leave")),wa("gear",J.customize,()=>this.open("settings"))),n.tek||this.icons.append(wa("talk",J.talk,()=>this.open("talk"))),document.fullscreenEnabled&&matchMedia("(pointer: coarse)").matches&&this.icons.append(wa("full",J.fullscreen,()=>{this.goFull()})),this.icons.append(this.purse),e.append(this.bubbleLayer,this.bar,this.sides,this.status,this.actions,this.toasts,this.banner,K("p",{className:"rotate"},J.rotate),this.offline,this.overlay),addEventListener("pointerdown",()=>s.unlock(),{capture:!0}),addEventListener("keydown",o=>{s.unlock(),o.key==="Escape"&&this.window&&this.open(null)}),addEventListener("resize",()=>this.placeSides()),setInterval(()=>this.showStatus(),500),this.listen()}host;page;sound;settings;wallet;bubbles=new Map;bubbleLayer=K("div",{className:"bubbles"});icons=K("div",{className:"icons"});info=K("div",{className:"info"});bar=K("header",{className:"bar"},this.icons,this.info);status=K("div",{className:"status"});toasts=K("div",{className:"toasts"});banner=K("div",{className:"banner-layer"});actions=K("div",{className:"actions"});sides=K("div",{className:"sides"});offline=K("p",{className:"offline",hidden:!0},J.offline);overlay=K("div",{className:"overlay"});purse=K("button",{className:"purse",onclick:()=>this.open("kantin")});window=null;needsName=!1;closedText=null;keys={};toastTimer=0;bannerTimer=0;game=null;talk;link;async goFull(){if(document.fullscreenElement)return document.exitFullscreen();await document.documentElement.requestFullscreen(),await screen.orientation.lock?.("landscape").catch(()=>{})}listen(){let{host:e}=this;e.addEventListener("pointerdown",t=>{!this.isAtTable||!(this.game instanceof Sn)||(e.setPointerCapture(t.pointerId),this.game.pointerDown(t.clientX,t.clientY))}),e.addEventListener("pointermove",t=>{let{game:n}=this;if(!this.isAtTable||!n){e.style.cursor="";return}if(n instanceof fs&&t.pointerType!=="mouse")return;let s=n instanceof Sn?n.pointerMove(t.clientX,t.clientY):n.point(t.clientX,t.clientY);e.style.cursor=s?"pointer":""}),e.addEventListener("pointerup",t=>{this.isAtTable&&this.game instanceof Sn&&this.game.pointerUp(t.clientX,t.clientY)&&this.open("sheet")}),e.addEventListener("pointercancel",()=>{this.game instanceof Sn&&this.game.pointerCancel()}),e.addEventListener("click",t=>{this.isAtTable&&this.game instanceof fs&&this.game.click(t.clientX,t.clientY)&&this.open("sheet")})}askName(e){this.needsName=e,this.refresh()}closed(e){this.closedText=e,this.refresh()}linked(e){this.offline.hidden=e}toast(e){this.toasts.replaceChildren(K("p",{},e)),clearTimeout(this.toastTimer),this.toastTimer=window.setTimeout(()=>this.toasts.replaceChildren(),1800+e.length*35)}announce(e){this.banner.replaceChildren(K("div",{className:`banner ${e.tone}`},K("strong",{},e.title),K("span",{},e.detail))),clearTimeout(this.bannerTimer),this.bannerTimer=window.setTimeout(()=>this.banner.replaceChildren(),2100)}bubble=(e,t)=>{if(this.bubbles.get(e)?.remove(),this.bubbles.delete(e),t===null||!this.game)return;let n=K("div",{className:"bubble"},t);this.bubbleLayer.append(n);let{x:s,y:r}=this.game.stage.bubblePoint(e),a=n.offsetWidth/2+10;n.style.left=`${Math.min(Math.max(s,a),this.host.clientWidth-a)}px`,n.style.top=`${Math.max(r-12,n.offsetHeight+14)}px`,this.bubbles.set(e,n)};get state(){return this.game?.state??null}get isAtTable(){return this.view===""||this.view==="talk"}get view(){return this.closedText?"closed":this.needsName!==!1?"name":this.state?this.window?this.window:this.state.evre==="lobi"?"lobby":this.state.evre==="oyun"?"":"result":"loading"}open(e){this.window=this.window===e?null:e,e==="kantin"&&this.game&&(this.game.desk.message=J.kantinHello),this.refresh()}update(e,t,n){if(this.keys[e]===t)return;this.keys[e]=t;let s=document.activeElement?.dataset.key;n(),s&&document.querySelector(`[data-key="${CSS.escape(s)}"]`)?.focus({preventScroll:!0})}refresh(){let e=this.state,t=this.view,n=e?.evre==="oyun";this.bar.hidden=!e||t==="closed"||t==="name",this.bubbleLayer.hidden=!n||!(this.isAtTable||t==="kantin"),this.update("purse",String(this.wallet.balance),()=>this.purse.replaceChildren(fr(this.wallet.balance),J.kantin)),this.game&&this.showInfo(this.game),this.showStatus(),this.showActions(),this.update("overlay",t+this.overlayKey(t),()=>{let s=this.overlay.firstElementChild?.scrollTop??0,r=this.overlay.dataset.view===t;this.overlay.className=`overlay v-${t}${r?" still":""}`,this.overlay.dataset.view=t,this.overlay.onclick=["settings","kantin","sheet","talk","leave","quit"].includes(t)?o=>{o.target===this.overlay&&this.open(null)}:null;let a=this.content(t);this.overlay.replaceChildren(...a?[a]:[]),r&&a&&(a.scrollTop=s)})}overlayKey(e){let t=this.state;switch(e){case"name":return String(this.needsName);case"lobby":return JSON.stringify([t.koltuklar,t.ayar,t.sahip]);case"result":return JSON.stringify([t.no,t.koltuklar,t.sahip,this.game.reward]);case"sheet":return JSON.stringify(this.game.sheet);case"kantin":return JSON.stringify([this.wallet.balance,this.game.desk.message,Si.map(n=>this.game.desk.obstacle(n))]);case"leave":return JSON.stringify([t.evre,t.sahip]);default:return""}}content(e){switch(e){case"closed":return this.box("notice",K("h2",{},this.closedText),this.home());case"name":return this.nameForm();case"lobby":return this.lobby(this.state);case"result":return this.result(this.game);case"sheet":return K("section",{className:"sheet-box"},this.sheetCanvas(this.game),K("button",{className:"gold",onclick:()=>this.open(null)},J.closeSheet));case"settings":return this.settingsPanel();case"kantin":return this.kantin(this.game);case"talk":return this.phrases();case"leave":return this.leaveBox(this.state);case"quit":return this.confirm(J.quitGame,J.confirmQuit,()=>{this.window=null,this.link.send("lobi")});default:return null}}box(e,...t){return K("section",{className:`box ${e}`},...t)}home(){return K("a",{className:"gold",href:"/kiraathane"},J.goHome)}showInfo(e){let{state:t}=e,n=t.m;if(this.info.hidden=!n,!n)return;let s=t.oyun==="pisti"?[J.deck(n.deste),J.playingTo(t.ayar.hedef)]:(r=>[J.hand(r.el_no,r.el_sayisi),J.stock(r.deste),...r.katlama?[J.bar(r.baraj,r.cift_baraj)]:[]])(n);this.update("info",s.join("|"),()=>this.info.replaceChildren(...s.map(r=>K("span",{},r))))}showStatus(){let{game:e}=this,t=this.state;if(!e||!t?.m||t.evre!=="oyun"||!this.isAtTable){this.update("status","",()=>this.status.replaceChildren());return}let n=e instanceof Sn&&e.isDealing,s=t.m.sira,r=e.deadline===null?null:Math.max(0,Math.ceil((e.deadline-performance.now())/1e3)),a="";t.koltuklar[0].uzak?a=J.botPlays:e.isMyTurn?a=t.oyun==="pisti"?J.pickCard:t.m.evre==="cek"?J.drawTile:J.throwTile:s&&!n&&!t.koltuklar[s].bot&&(a=J.turnOf(t.koltuklar[s].ad));let o=t.oyun==="pisti"?20:40,l=a&&r!==null&&r<=o&&!t.koltuklar[0].uzak?r:null;this.update("status",`${a}|${l}`,()=>{this.status.className=`status${t.oyun==="pisti"?" low":""}${e.isMyTurn?" mine":""}${l!==null&&l<=8?" late":""}`,this.status.replaceChildren(...a?[K("p",{},a,l!==null&&K("b",{},String(l)))]:[]),a===J.botPlays&&this.status.append(K("button",{className:"gold",onclick:()=>{this.link.send("buradayim")}},J.here))})}showActions(){let{game:e}=this;if(!(e instanceof Sn)||e.state.evre!=="oyun"||!this.isAtTable||!e.state.m||e.isDealing){this.update("actions","",()=>this.actions.replaceChildren()),this.update("sides","",()=>this.sides.replaceChildren());return}let t=e.state.m,n=e.openKind,s=e.canPlay,r=[n,s,e.canReturn,e.selected!==null,e.workTarget!==null,e.canAutoWork,e.isAssisted,e.seriesPoints,e.pairs.length,t.baraj,t.cift_baraj,e.left];this.update("actions",JSON.stringify(r),()=>{let a=(l,c,u,h)=>K("button",{className:"gold",key:l,disabled:!u,onclick:h},c),o=!n&&(e.seriesPoints>=t.baraj||e.pairs.length>=t.cift_baraj);this.actions.replaceChildren(...[e.isAssisted&&K("p",{className:o?"counter ready":"counter"},...n?[`Elde ${e.left} kald\u0131`]:[K("b",{},`${e.seriesPoints}/${t.baraj}`),K("small",{},`\xC7ift ${e.pairs.length}/${t.cift_baraj}`)]),n!=="cift"&&a("seri",n?J.lay.seri:J.open.seri,s,()=>e.lay("seri")),n!=="seri"&&a("cift",n?J.lay.cift:J.open.cift,s,()=>e.lay("cift")),e.isAssisted&&n&&(e.workTarget!==null?a("isle",J.work,!0,()=>e.work()):a("isle",J.autoWork,e.canAutoWork,()=>{e.autoWork()})),e.canReturn&&a("geri",J.giveBack,!0,()=>e.giveBack()),a("at",J.throw,s&&e.selected!==null,()=>e.discard())].filter(l=>l!==!1&&l!==null))}),this.update("sides",String(e.isAssisted),()=>{this.sides.replaceChildren(...e.isAssisted?[K("button",{onclick:()=>e.sort("seri")},J.sortSeries),K("button",{onclick:()=>e.sort("cift")},J.sortPairs)]:[]),this.placeSides()})}placeSides(){if(!(this.game instanceof Sn))return;let{stage:e}=this.game;[...this.sides.children].forEach((t,n)=>{let{x:s,y:r}=e.rackSide(n===0);t.style.left=`${Math.min(Math.max(s,27),this.host.clientWidth-27)}px`,t.style.top=`${r}px`})}phrases(){return K("section",{className:"phrases"},...Ba.map((e,t)=>K("button",{onclick:async()=>{this.open(null);let n=await this.link.send("laf",{i:t});n.hata&&this.toast(n.hata)}},e)))}get savedName(){try{return localStorage.getItem("parti:ad")||this.page.uye}catch{return this.page.uye}}nameForm(){let e=K("input",{value:this.savedName,maxLength:14,placeholder:J.namePlaceholder,required:!0});e.setAttribute("autocomplete","nickname");let t=K("form",{className:"box name-form",onsubmit:n=>{n.preventDefault();let s=e.value.trim();s&&this.sit(s)}},K("h2",{},J.nameTitle(this.page.sahip)),K("p",{},this.page.oyun==="pisti"?J.pisti:J.okey),typeof this.needsName=="string"&&K("p",{className:"error"},this.needsName),K("label",{},K("span",{},J.name),e),K("button",{className:"gold",type:"submit"},J.sit));return setTimeout(()=>e.focus()),t}sit(e){if(!this.page.tek)try{localStorage.setItem("parti:ad",e)}catch{}this.needsName=!1,this.link.setName(e),this.refresh()}get url(){return`${location.origin}/kiraathane/${this.page.kod}`}lobby(e){let t=(l,c)=>{this.link.send(l,c).then(u=>{u.hata&&this.toast(u.hata)})},n=e.koltuklar.map((l,c)=>c?l.ad:J.you),s=e.koltuklar.find(l=>l.sahip)?.ad??"",r=(l,c,u,h,d,f)=>K("fieldset",{disabled:!e.sahip},K("legend",{},c),K("div",{className:"chips"},...u.map(g=>{let y=K("button",{className:"chip",key:`${l}:${String(g.value)}`,onclick:()=>f(g.value)},g.title);return y.setAttribute("aria-pressed",String(g.value===h)),y})),K("small",{},d)),a=e.ayar,o=e.oyun==="pisti"?hc(e.ayar.hedef,e.ayar.kisi):dc(e.ayar.el);return this.box(e.tek?"lobby solo":"lobby",K("header",{},K("h1",{},e.oyun==="pisti"?J.pisti:J.okey),K("p",{className:"prize"},fr(J.prize(o)))),!e.tek&&K("div",{className:"social"},this.invite(e),K("h2",{},J.seats),K("ul",{className:"seats"},...[...e.koltuklar].sort((l,c)=>l.yer-c.yer).map(l=>{let c=l===e.koltuklar[0];return K("li",{className:l.bot?"bot":l.bagli?"":"gone"},K("i",{ariaHidden:"true"},l.ad.slice(0,1).toLocaleUpperCase("tr")),K("span",{},c?`${l.ad} (${J.you.toLocaleLowerCase("tr")})`:l.ad,K("small",{},l.bot?J.empty:l.bagli?l.sahip?J.host:"":J.away)),e.koltuklar.length>2&&!c&&(l.bot||e.sahip)&&K("button",{className:"link",key:`otur:${l.yer}`,onclick:()=>t("otur",{yer:l.yer})},l.bot?J.moveHere:J.swapSeat),!c&&!l.bot&&e.sahip&&K("button",{className:"link",key:`kaldir:${l.yer}`,onclick:()=>t("cikar",{yer:l.yer})},J.kick))}))),K("div",{className:"rules"},!e.tek&&r("oyun","Ne oynayal\u0131m?",[{value:"pisti",title:J.pisti},{value:"okey",title:J.okey}],e.oyun,"",l=>t("ayar",{ad:"oyun",deger:l})),...Nh[e.oyun].map(l=>r(l.key,l.title,l.options,a[l.key],l.detail(a[l.key],n),c=>t("ayar",{ad:l.key,deger:c})))),K("footer",{},K("button",{className:"ghost",onclick:()=>this.leave()},J.leave),K("button",{className:"ghost",onclick:()=>this.open("settings")},J.customize),e.sahip?K("button",{className:"gold big",key:"basla",onclick:()=>t("basla")},e.tek?J.sit:J.start):K("p",{},J.waitHost(s))))}invite(e){let t=J.shareText(e.oyun==="pisti"?J.pisti:J.okey),n=K("button",{className:"gold",key:"kopyala",onclick:async()=>{try{await navigator.clipboard.writeText(this.url)}catch{prompt(J.copy,this.url);return}n.textContent=J.copied,setTimeout(()=>{n.textContent=J.copy},1600)}},J.copy);return K("div",{className:"invite"},K("p",{},K("small",{},J.code),K("strong",{},`${e.kod.slice(0,2)} ${e.kod.slice(2)}`)),K("div",{className:"row"},n,K("a",{className:"gold wa",href:`https://wa.me/?text=${encodeURIComponent(`${t} ${this.url}`)}`,target:"_blank",rel:"noopener"},J.whatsapp),"share"in navigator&&matchMedia("(pointer: coarse)").matches&&K("button",{className:"ghost",onclick:()=>{navigator.share({text:t,url:this.url}).catch(()=>{})}},J.share)))}leaveBox(e){return e.evre==="lobi"?this.confirm(J.leave,"",()=>this.leave()):this.box("notice",K("h2",{},J.leave),!e.tek&&K("p",{},J.confirmLeave),K("div",{className:"row"},K("button",{className:"gold",onclick:()=>this.open(null)},J.backToTable),e.sahip&&K("button",{className:"ghost",onclick:()=>this.open("quit")},J.quitGame),K("button",{className:"ghost",onclick:()=>this.leave()},J.leave)))}confirm(e,t,n){return this.box("notice",K("h2",{},e),t&&K("p",{},t),K("div",{className:"row"},K("button",{className:"ghost",onclick:()=>this.open(null)},J.no),K("button",{className:"gold",onclick:n},J.yes)))}async leave(){await this.link.leave(),location.href="/kiraathane"}sheetCanvas(e){let{sheet:t}=e,n=jl(t);return n.className="paper",n.setAttribute("role","img"),n.setAttribute("aria-label",`${J.sheet}. ${t.columns.map((s,r)=>`${s}: ${t.totals[r]}`).join(", ")}`),n}result(e){let t=e.state,n=e.names,s,r;if(t.oyun==="pisti"){let h=t.m,d=Math.max(...h.sonuc.map(f=>f.toplam));s=t.evre!=="son"?J.handOver:h.kazanan[0]===0?J.youWon:J.won(n[h.kazanan[0]]),r=h.sonuc.map(f=>({value:f.toplam,text:J.detail(f),isGood:f.toplam===d}))}else{let h=t.m,d=f=>f.map(g=>n[g]).join(" ve ");s=t.evre!=="son"?h.biten===null?J.tilesOut:`${h.el_no}. el bitti`:h.onde.length>1?J.tie(h.onde.map(d).join(", ")):h.onde[0].includes(0)?h.esli?J.teamWon:J.youWon:J.won(d(h.onde[0])),r=h.sonuc.map(f=>({value:f.toplam,text:np(h,f),isGood:f.toplam<0}))}let a=t.koltuklar.filter(h=>!h.bot&&h.bagli&&!h.uzak),o=a.filter(h=>h.hazir).length,l=t.koltuklar.find(h=>h.sahip)?.ad??"",c;t.evre==="elsonu"?c=t.koltuklar[0].hazir?K("p",{className:"waiting"},J.waitingOthers(o,a.length)):K("button",{className:"gold",key:"devam",onclick:()=>{this.link.send("devam")}},J.nextHand):t.sahip?c=K("div",{className:"row"},K("button",{className:"ghost",onclick:()=>{this.link.send("lobi")}},J.menu),K("button",{className:"gold",key:"yeni",onclick:()=>{this.link.send("basla")}},J.newGame)):c=K("p",{className:"waiting"},J.hostStarts(l));let u=K("div",{className:"report"},K("h2",{},s),...r.map((h,d)=>K("div",{className:h.isGood?"entry best":"entry"},K("b",{},n[d]),K("b",{className:"value"},h.value>0?`+${h.value}`:String(h.value)),K("small",{},h.text))),e.reward&&K("div",{className:"reward"},...e.reward.parts.map(h=>K("p",{},h.title,fr(`+${h.amount}`))),K("button",{className:"link",onclick:()=>this.open("kantin")},J.toKantin)),c);return K("section",{className:"sheet-box"},this.sheetCanvas(e),u)}kantin(e){let{desk:t}=e,n=(r,a)=>[K("h3",{},r),K("div",{className:"shelf"},...a.map(o=>{let l=this.wallet.keepsakes.includes(o.id),c=K("button",{key:o.id,className:t.obstacle(o)?"cell off":"cell",onclick:async()=>{await t.order(o),this.refresh()}},yp(o.id),K("b",{},o.title),K("small",{},o.detail),l?K("span",{className:"owned"},J.owned):fr(o.price));return c.setAttribute("aria-label",`${o.title}, ${l?J.owned:`${o.price} ${J.coins}`}`),c}))],s=K("p",{className:"tea-man"},`\u201C${t.message}\u201D`);return s.setAttribute("role","status"),this.box("kantin",K("header",{},K("div",{},K("h2",{},J.kantin),s),fr(this.wallet.balance),K("button",{className:"gold",key:"kapat",onclick:()=>this.open(null)},J.closeSheet)),...n(J.fromStove,Si.filter(r=>r.kind!=="keepsake")),...n(J.forTable,Si.filter(r=>r.kind==="keepsake")))}settingsPanel(){let e=this.settings,t=[],n=()=>t.forEach(f=>f()),s=()=>{this.game?.stage.apply(e),La(e)},r=(f,g,y,m)=>{let p=K("span"),x=K("div",{className:"swatches"});return t.push(()=>{p.textContent=g.find(T=>T.id===e[y]).title,x.replaceChildren(...g.map(T=>{let M=K("button",{className:m?"thumb":"swatch",title:T.title,onclick:()=>{e[y]=T.id,s(),n()}});return M.setAttribute("aria-label",T.title),M.setAttribute("aria-pressed",String(T.id===e[y])),m?M.append(m(T.id)):M.style.setProperty("--c",`#${T.hex.toString(16).padStart(6,"0")}`),M}))}),K("fieldset",{},K("legend",{},f,p),x)},a=lr.find(f=>f.suit===1&&f.rank===7),o=K("span"),l=K("input",{type:"range",min:"0",max:"100",value:String(Math.round(e.volume*100))});l.setAttribute("aria-label",J.volume);let c=()=>{o.textContent=e.volume===0?J.muted:`%${Math.round(e.volume*100)}`};l.oninput=()=>{e.volume=Number(l.value)/100,this.sound.setVolume(e.volume),c()},l.onchange=()=>{this.page.oyun==="okey"?this.sound.tileRow():this.sound.play("collect"),La(e)};let u=(f,g)=>{let y=K("input",{type:"checkbox",checked:e[f]});return y.onchange=()=>{e[f]=y.checked,this.talk.voicesOn=e.voices,this.talk.argoOn=e.argo,this.talk.swearingOn=e.kufur,La(e)},K("label",{},y,g)};c();let h=this.page.oyun==="pisti"?[r(J.pattern,Th,"pattern",f=>_a(f,e.back,.2)),r(J.back,ka,"back"),r(J.face,wh,"face",f=>ic(a,f,.2))]:[],d=K("section",{className:"panel"},K("div",{className:"panel-head"},K("h2",{},J.customize),K("button",{className:"gold",onclick:()=>this.open(null)},J.done)),r(J.felt,Pa,"felt"),r(J.wood,Ia,"wood"),...h,K("fieldset",{},K("legend",{},J.volume,o),l,u("voices",J.voices),u("argo",J.argo),u("kufur",J.kufur)),K("button",{className:"ghost",onclick:()=>{let{felt:f,wood:g,pattern:y,back:m,face:p}=Ca;Object.assign(e,{felt:f,wood:g,pattern:y,back:m,face:p}),s(),n()}},J.reset));return n(),d}};async function u_(){let i=window.KIRAATHANE,e=document.getElementById("table"),t=document.getElementById("ui"),n=d=>t.append(Object.assign(document.createElement("p"),{className:"fatal",textContent:d}));if(!("io"in window))return n(J.noScript);await Promise.allSettled(['700 20px "Tinos"','700 20px "Playfair Display"','900 20px "Playfair Display"','700 20px "Caveat"'].map(d=>document.fonts.load(d,"AK\u011F\u0131\u015F")));let s=Rh(),r=new Na,a=new oc(s.volume),o=new lc(t,e,i,a,s,r),l=new Oa(a,o.bubble);l.voicesOn=s.voices,l.argoOn=s.argo,l.swearingOn=s.kufur,o.talk=l;let c=null,u=new Da(i.kod,{state:d=>{if(d.oyun!==i.oyun)return location.reload();if(c)return c.receive(d);try{c=h(d)}catch(f){return console.error(f),n(J.noWebGL)}o.game=c,c.start(d),document.body.classList.add("ready")},moment:d=>c?.moment(d),link:d=>o.linked(d),needName:d=>{i.tek?o.sit(J.you):i.kuran&&d===null&&o.savedName?o.sit(o.savedName):o.askName(d)},closed:d=>o.closed(d)});o.link=u,o.refresh();function h(d){let f={host:e,settings:s,sound:a,talk:l,link:u,wallet:r,changed:()=>o.refresh(),toast:g=>o.toast(g),announce:g=>o.announce(g),isAtTable:()=>o.isAtTable};return d.oyun==="pisti"?new fs(f,new rc(e,s),d):new Sn(f,new sc(e,s),d)}["localhost","127.0.0.1"].includes(location.hostname)&&Object.assign(window,{masa:{get game(){return c},talk:l,wallet:r,ui:o,link:u,sound:a}})}u_();})();
/*! Bundled license information:

three/build/three.core.js:
three/build/three.module.js:
  (**
   * @license
   * Copyright 2010-2026 Three.js Authors
   * SPDX-License-Identifier: MIT
   *)
*/
