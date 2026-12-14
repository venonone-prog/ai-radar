const translations = {
  en: {
    navLatest:"Latest",navAbout:"About",eyebrow:"YOUR SIGNAL IN THE AI NOISE",
    headline:'The world of AI.<br><span>One clear radar.</span>',
    lead:"A curated overview of artificial intelligence, robotics and the technologies shaping tomorrow.",
    explore:"Explore the latest",updated:"A clearer view of what's next",liveDesk:"THE NEWS DESK",
    latestHeading:"Latest signals",searchLabel:"Search articles",searchPlaceholder:"Search stories…",
    empty:"No stories match your search.",demoNote:"Demo content for the first version. Automated news collection will be added in the next phase.",
    aboutEyebrow:"WHY AI RADAR",aboutHeading:"Less noise. More signal.",
    aboutText:"AI Radar is an independent project designed to make important developments in AI and technology easier to follow. Stories will be sourced, checked and summarized with clear links to the original publishers.",
    footerNote:"Independent technology briefing",all:"All"
  },
  cs: {
    navLatest:"Nejnovější",navAbout:"O projektu",eyebrow:"VÁŠ SIGNÁL V ŠUMU UMĚLÉ INTELIGENCE",
    headline:'Svět umělé inteligence.<br><span>Jeden přehledný radar.</span>',
    lead:"Výběr novinek z umělé inteligence, robotiky a technologií, které formují budoucnost.",
    explore:"Prozkoumat novinky",updated:"Jasnější pohled na to, co přichází",liveDesk:"REDAKCE",
    latestHeading:"Nejnovější signály",searchLabel:"Hledat články",searchPlaceholder:"Hledat novinky…",
    empty:"Vyhledávání neodpovídá žádným článkům.",demoNote:"Ukázkový obsah první verze. Automatické získávání zpráv doplníme v další fázi.",
    aboutEyebrow:"PROČ AI RADAR",aboutHeading:"Méně šumu. Více podstatných informací.",
    aboutText:"AI Radar je nezávislý projekt, jehož cílem je zpřístupnit důležité novinky ze světa AI a technologií. Články budou mít uvedený zdroj, kontrolu a stručné shrnutí s odkazem na původního vydavatele.",
    footerNote:"Nezávislý přehled technologických novinek",all:"Vše"
  }
};
const articles = [
  {id:1,category:"AI",date:"2026-12-08",source:"AI Radar demo",url:"https://openai.com/news/",title:{en:"How frontier AI is changing the way people work",cs:"Jak pokročilá AI mění způsob, jakým lidé pracují"},summary:{en:"A sample editorial card showing how a concise, source-linked news summary will appear.",cs:"Ukázková karta článku. Ostré zprávy budou obsahovat stručné shrnutí a odkaz na původní zdroj."}},
  {id:2,category:"Robotics",date:"2026-12-07",source:"AI Radar demo",url:"https://deepmind.google/discover/blog/",title:{en:"Robotics moves closer to useful everyday applications",cs:"Robotika se přibližuje praktickému každodennímu využití"},summary:{en:"A sample story slot for developments in humanoid robots, automation and embodied AI.",cs:"Ukázkové místo pro novinky o humanoidních robotech, automatizaci a fyzické AI."}},
  {id:3,category:"Business",date:"2026-12-06",source:"AI Radar demo",url:"https://www.microsoft.com/en-us/research/",title:{en:"The business models emerging around AI products",cs:"Jaké obchodní modely vznikají kolem AI produktů"},summary:{en:"A sample card for market analysis, investment announcements and AI adoption.",cs:"Ukázková karta pro analýzy trhu, investiční oznámení a zavádění AI ve firmách."}},
  {id:4,category:"Software",date:"2026-12-05",source:"AI Radar demo",url:"https://github.blog/",title:{en:"Developer tools are being reshaped by AI assistants",cs:"AI asistenti mění nástroje pro vývojáře"},summary:{en:"A sample story about coding agents, developer workflows and new software tools.",cs:"Ukázkový článek o programovacích agentech, vývojářských postupech a nových nástrojích."}},
  {id:5,category:"AI",date:"2026-12-04",source:"AI Radar demo",url:"https://www.anthropic.com/news",title:{en:"A practical guide to evaluating AI assistants",cs:"Praktický průvodce hodnocením AI asistentů"},summary:{en:"A sample explainer slot for comparisons, benchmarks and responsible AI use.",cs:"Ukázkové místo pro srovnání, benchmarky a odpovědné používání AI."}},
  {id:6,category:"Robotics",date:"2026-12-03",source:"AI Radar demo",url:"https://www.nvidia.com/en-us/research/",title:{en:"Simulation is accelerating the development of robots",cs:"Simulace urychlují vývoj robotů"},summary:{en:"A sample card for research and engineering advances in robotics.",cs:"Ukázková karta pro výzkumné a technické pokroky v robotice."}}
];
let language = "en", activeCategory = "All";
const grid = document.querySelector("#articleGrid"), filters = document.querySelector("#categoryFilters");
const categories = ["All","AI","Robotics","Business","Software"];
function renderFilters(){
  filters.innerHTML = "";
  categories.forEach(cat=>{
    const b=document.createElement("button"); b.className="filter-btn"+(activeCategory===cat?" active":"");
    b.textContent=cat==="All"?translations[language].all:cat; b.type="button";
    b.addEventListener("click",()=>{activeCategory=cat;renderFilters();renderArticles()});filters.appendChild(b);
  });
}
function renderArticles(){
  const q=document.querySelector("#searchInput").value.trim().toLowerCase();
  const shown=articles.filter(a=>(activeCategory==="All"||a.category===activeCategory)&&
    (a.title[language]+" "+a.summary[language]+" "+a.category+" "+a.source).toLowerCase().includes(q));
  grid.innerHTML="";
  shown.forEach(a=>{
    const card=document.createElement("article");card.className="article-card";
    const top=document.createElement("div");top.className="article-top";
    const cat=document.createElement("span");cat.className="article-category";cat.textContent=a.category;
    const date=document.createElement("time");date.dateTime=a.date;date.textContent=new Date(a.date+"T12:00:00").toLocaleDateString(language==="cs"?"cs-CZ":"en-GB");
    top.append(cat,date);
    const h=document.createElement("h3");h.textContent=a.title[language];
    const p=document.createElement("p");p.textContent=a.summary[language];
    const bottom=document.createElement("div");bottom.className="article-bottom";
    const source=document.createElement("span");source.textContent=a.source;
    const link=document.createElement("a");link.href=a.url;link.target="_blank";link.rel="noopener noreferrer";link.textContent=language==="cs"?"Původní zdroj ↗":"Original source ↗";
    bottom.append(source,link);card.append(top,h,p,bottom);grid.appendChild(card);
  });
  document.querySelector("#emptyState").hidden=shown.length>0;
}
function applyLanguage(){
  document.documentElement.lang=language;
  document.querySelectorAll("[data-i18n]").forEach(el=>{
    const key=el.dataset.i18n;if(translations[language][key])el.innerHTML=translations[language][key];
  });
  document.querySelectorAll("[data-i18n-placeholder]").forEach(el=>el.placeholder=translations[language][el.dataset.i18nPlaceholder]);
  document.querySelector("#languageToggle").textContent=language.toUpperCase();
  renderFilters();renderArticles();
}
document.querySelector("#languageToggle").addEventListener("click",()=>{language=language==="en"?"cs":"en";applyLanguage()});
document.querySelector("#searchInput").addEventListener("input",renderArticles);
document.querySelector("#year").textContent=new Date().getFullYear();
applyLanguage();
