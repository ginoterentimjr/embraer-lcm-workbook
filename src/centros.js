(function(){
var raiz=document.querySelector("[data-centros]");if(!raiz)return;
function $$(s,el){return Array.prototype.slice.call((el||document).querySelectorAll(s))}
function dec(k){try{return decodeURIComponent(escape(atob(k)))}catch(e){return ""}}
function ler(k){try{return JSON.parse(localStorage.getItem("emblcm-centros-"+k)||"null")}catch(e){return null}}
function gravar(k,v){try{localStorage.setItem("emblcm-centros-"+k,JSON.stringify(v))}catch(e){}}
var feitas=ler("feitas")||{};
/* ilha */
function marcaIlha(nome){$$("[data-ilha]").forEach(function(b){b.setAttribute("aria-pressed",b.getAttribute("data-ilha")===nome?"true":"false")});
  $$("[data-ilha-nome]").forEach(function(s){s.textContent=nome?("Ilha: "+nome):""})}
$$("[data-ilha]").forEach(function(b){b.addEventListener("click",function(){var n=b.getAttribute("data-ilha");gravar("ilha",n);marcaIlha(n)})});
marcaIlha(ler("ilha")||"");
/* navegação */
function selos(){$$("[data-selo]").forEach(function(s){var id=s.getAttribute("data-selo");s.hidden=!feitas[id]});
  var n=Object.keys(feitas).filter(function(k){return feitas[k]}).length;var t=document.querySelector("[data-total]");if(t)t.textContent=n+" de 3"}
function mostra(){var id=(location.hash||"").replace("#","");var ok=document.getElementById("est-"+id);
  $$("[data-estacao]").forEach(function(s){s.hidden=s!==ok});var hub=document.querySelector("[data-hub]");if(hub)hub.hidden=!!ok;
  window.scrollTo(0,0);selos()}
window.addEventListener("hashchange",mostra);mostra();
/* correção */
function confete(){if(window.matchMedia&&window.matchMedia("(prefers-reduced-motion: reduce)").matches)return;
  var c=document.createElement("canvas");c.className="confete";document.body.appendChild(c);var x=c.getContext("2d");
  var W=c.width=window.innerWidth,H=c.height=window.innerHeight,cores=["#E5662C","#C9A24D","#6B4A6E","#2E6E5E","#B04A1C","#E7C972"],P=[];
  for(var i=0;i<140;i++)P.push({x:W/2+(Math.random()-.5)*W*.3,y:H*.35,vx:(Math.random()-.5)*14,vy:-Math.random()*14-4,r:Math.random()*6+4,c:cores[i%cores.length],a:Math.random()*6});
  var t0=null;function passo(t){if(!t0)t0=t;var d=(t-t0)/1000;x.clearRect(0,0,W,H);
    P.forEach(function(p){p.vy+=.45;p.x+=p.vx;p.y+=p.vy;p.a+=.2;x.save();x.translate(p.x,p.y);x.rotate(p.a);x.fillStyle=p.c;x.fillRect(-p.r/2,-p.r/4,p.r,p.r/2);x.restore()});
    if(d<2.6)requestAnimationFrame(passo);else c.remove()}
  requestAnimationFrame(passo)}
$$("[data-estacao]").forEach(function(est){
  var id=est.getAttribute("data-estacao"),btn=est.querySelector("[data-corrigir]"),ver=est.querySelector("[data-ver]"),
      placar=est.querySelector("[data-placar]"),festa=est.querySelector("[data-festa]"),sels=$$("select[data-k]",est);
  sels.forEach(function(s){s.addEventListener("change",function(){s.classList.remove("ok","erro");var r=s.parentNode.querySelector(".resp");if(r)r.remove()})});
  btn.addEventListener("click",function(){var certos=0,vazios=0;
    sels.forEach(function(s){var v=s.value,r=dec(s.getAttribute("data-k"));s.classList.remove("ok","erro");
      if(!v){vazios++;s.classList.add("erro");return}if(v===r){certos++;s.classList.add("ok")}else s.classList.add("erro")});
    placar.hidden=false;placar.textContent=certos+" de "+sels.length+" certos"+(vazios?" · "+vazios+" sem resposta":"");
    var tudo=certos===sels.length;
    $$("[data-porque]",est).forEach(function(p){var it=p.closest(".it");var todos=$$("select",it).every(function(s){return s.classList.contains("ok")});p.hidden=!todos});
    ver.hidden=tudo;festa.hidden=!tudo;
    if(tudo){feitas[id]=true;gravar("feitas",feitas);selos();confete()}});
  ver.addEventListener("click",function(){sels.forEach(function(s){if(s.classList.contains("ok"))return;var r=dec(s.getAttribute("data-k"));
      var old=s.parentNode.querySelector(".resp");if(old)old.remove();var b=document.createElement("span");b.className="resp";b.textContent="Resposta: "+r;s.parentNode.appendChild(b)});
    $$("[data-porque]",est).forEach(function(p){p.hidden=false})});
});
})();
