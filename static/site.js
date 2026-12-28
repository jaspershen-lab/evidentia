const zh = document.documentElement.lang.startsWith("zh");
const filters = document.querySelector("#filters");
if (filters) {
  filters.hidden = false;
  const input = filters.querySelector('input');
  const buttons = [...filters.querySelectorAll('button')];
  const cards = [...document.querySelectorAll('.case')];
  let tag = "all";
  function filter() {
    const q = input.value.trim().toLowerCase();
    buttons.forEach(b => b.setAttribute('aria-pressed',b.dataset.filter===tag));
    let n = 0;
    cards.forEach(c=>{
      c.hidden = (tag !== 'all' && !c.dataset.tags.split(" ").includes(tag)) || !c.textContent.toLowerCase().includes(q);
      if (!c.hidden) n++;
    });
    document.querySelector('#count').textContent = n ? (zh ? '显示 '+n+' 篇 · 点击标题展开' : n+' articles · Select a title to expand') : (zh?'没有匹配项，请清空搜索或切换分类。':'No matches. Clear search or change the filter.');
  }
  buttons.forEach(b=>b.addEventListener("click",()=>{tag=b.dataset.filter; filter()}));
  input.addEventListener("input",filter);
  filter();
  function reveal(){
    const target = document.getElementById(location.hash.slice(1));
    if (target?.classList.contains("case")){
      if (target.hidden) {tag="all"; input.value="";filter()}
      target.open=true;
      target.scrollIntoView();
    }
  }
  window.addEventListener("hashchange",reveal);
  reveal();
}
const language = document.querySelector('.lang');
if(language) language.addEventListener('click',()=>{
  const id=location.hash.slice(1);
  if(/^(G\d+|RW\d+|D4|B5|C7)$/.test(id))language.hash=id;
});
const readout=document.querySelector(".readout");
if (readout) {
  const notes=zh?{
    D4:['公式含失效引用','核对之前的工作簿，确认原公式指向哪一格。'],
    B5:['公式位置出现常数','相邻行用公式计算。查原始记录，确认 45 是否为有依据的例外。'],
    C7:['求和范围改变','公式引用上一行的 B6。核实是否应只计算第 7 行。']
  }:{
    D4:['Broken reference','Check an earlier workbook to find the intended reference.'],
    B5:['A constant among formulas','Adjacent rows use formulas. Check whether 45 is a documented exception.'],
    C7:['A changed sum range','The formula includes the previous row. Should the total cover row 7 alone?']
  };
  const cells = [...document.querySelectorAll('.cell')];
  function select(cell) {
    const key = cell.hash.slice(1);
    cells.forEach(c=>c.classList.toggle('chosen',c===cell));
    readout.querySelector('b').textContent=key;
    readout.querySelector('strong').textContent=notes[key][0];
    readout.querySelector('p').textContent=notes[key][1];
    const a=readout.querySelector('a') || document.createElement('a');
    a.href=cell.href;
    a.textContent=zh?'查看步骤 →':'Review steps →';
    readout.lastElementChild.appendChild(a);
  }
  for (const cell of cells) {
    cell.setAttribute('aria-controls','readout');
    cell.setAttribute('aria-label',cell.hash.slice(1)+' '+cell.textContent);
    cell.addEventListener('click',e=>{if(!e.metaKey&&!e.ctrlKey){e.preventDefault();select(cell)}});
  }
  select(cells[0]);
}
