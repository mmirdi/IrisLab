const byId = id => document.getElementById(id);
const fields = [...document.querySelectorAll('input')];
const sample = byId('sample');
const colors = {setosa:'#00877a', versicolor:'#d46923', virginica:'#6546cc'};
const species = Object.keys(colors);
const dot = s => '<span class="dot" style="background:'+colors[s]+'"></span>';
const number = x => x.toFixed(3).replace('.', ',');

// В каждой строке таблицы хранятся номер, четыре размера и вид.
function distance(x, row) {
    let sum = 0;
    for (let i=0; i<4; i++) sum += (x[i] - row[i+1]) ** 2;
    return Math.sqrt(sum);
}

function predict(x) {
    const all = train.map(row => ({id:row[0], kind:row[5], d:distance(x,row)}));
    all.sort((a,b) => a.d - b.d);
    const near = all.slice(0,5);
    const votes = {setosa:0, versicolor:0, virginica:0};
    for (const item of near) votes[item.kind]++;
    const order = [...species].sort((a,b) => votes[b] - votes[a]);
    return {near, votes, order, winner:order[0]};
}

function draw(x, near) {
    const xmax = Math.max(8, Math.ceil(x[2]*1.08)), ymax = Math.max(3, Math.ceil(x[3]*1.1));
    const X = n => 35 + n*400/xmax, Y = n => 193 - n*166/ymax;
    let svg = '<g font-size="11" fill="#595971"><text x="10" y="13">Ширина, см</text><text x="367" y="221">Длина, см</text>';
    for(let i=0;i<=6;i++){
        const v=i*ymax/6, y=Y(v);
        svg += '<path d="M35 '+y+' H435" stroke="#e3e2ef"/><text x="29" y="'+(y+4)+'" text-anchor="end">'+v.toFixed(1).replace('.',',')+'</text>';
    }
    for(let i=0;i<4;i++){
        const v=i*xmax/4;
        svg+='<text x="'+X(v)+'" y="212" text-anchor="middle">'+v.toFixed(1).replace('.',',')+'</text>';
    }
    for (const r of train) {
        svg+='<circle cx="'+X(r[3])+'" cy="'+Y(r[4])+'" r="3.7" fill="'+colors[r[5]]+'" opacity=".72"><title>№ '+r[0]+' · '+r[5]+'</title></circle>';
    }
    for (const n of near) {
        const r=train.find(row=>row[0]===n.id);
        svg+='<circle cx="'+X(r[3])+'" cy="'+Y(r[4])+'" r="7" stroke="#373947" fill="none"/>';
    }
    svg+='<path transform="translate('+X(x[2])+' '+Y(x[3])+')" d="M0 -12 L3 -4 12 -4 5 2 7 10 0 5 -7 10 -5 2 -12 -4 -3 -4Z" fill="#272538" stroke="white" stroke-width="1.5"/></g>';
    byId('plot').innerHTML=svg;
}

function clearPrediction(){
    byId('details').style.display='none';
    for(const key of ['name','lead','bar','votes','ref','error','rows','plot']) byId(key).textContent='';
    byId('label').textContent='Введите размеры и нажмите «Определить вид»';
}
function show(){
    clearPrediction();
    const x=fields.map(field=>Number(field.value.trim().replace(',','.')));
    const bad=x.findIndex((n,i)=>!/^\d+([.,]\d+)?$/.test(fields[i].value.trim()) || !(n>0 && n<100));
    if(bad>=0){
        byId('error').textContent='Введите число больше 0 и меньше 100 см во все четыре поля.';
        fields[bad].focus();
        return;
    }
    const {near,votes,order,winner}=predict(x);
    byId('label').textContent='Прогноз модели';
    byId('name').textContent='Iris '+winner;
    byId('lead').textContent=votes[winner]===votes[order[1]]?'Голоса разделились поровну. Выбор по алфавиту.':'К этому виду относятся '+votes[winner]+' из 5 соседей';
    byId('bar').innerHTML=order.map(s=>('<i style="background:'+colors[s]+'"></i>').repeat(votes[s])).join('');
    byId('votes').innerHTML=order.filter(s=>votes[s]).map(s=>'<span>'+dot(s)+s+' · '+votes[s]+'</span>').join('');
    const example=test.find(r=>r[0]===Number(sample.value));
    if(example) byId('ref').textContent='В исходных данных для № '+example[0]+' указан вид '+example[5]+'.';
    if(x.some((v,i)=> v<Math.min(...train.map(r=>r[i+1])) || v>Math.max(...train.map(r=>r[i+1]))))
        byId('ref').textContent+=' Некоторые значения выходят за пределы обучающей выборки.';
    byId('rows').innerHTML=near.map(r=>'<tr><td>'+r.id+'</td><td>'+dot(r.kind)+r.kind+'</td><td>'+number(r.d)+'</td></tr>').join('');
    byId('explain').textContent=votes[winner]===votes[order[1]] ? 'Два вида получили по два голоса. Первым по алфавиту идёт '+winner+'.' : near[0].kind===winner?'Ближайший сосед относится к предсказанному виду.':'Ближайший сосед № '+near[0].id+' относится к виду '+near[0].kind+'. Больше голосов у '+winner+'.';
    byId('details').style.display='';
    draw(x,near);
}
byId('key').innerHTML=species.map(s=>'<span>'+dot(s)+s+'</span>').join('');
for(const row of test) sample.add(new Option('Пример № '+row[0],row[0]));
sample.onchange=()=>{
    const r=test.find(row=>row[0]===Number(sample.value));
    fields.forEach((f,i)=>f.value=r?r[i+1].toFixed(1).replace('.',','):'');
    if(r) show(); else {clearPrediction(); fields[0].focus();}
};
fields.forEach(f=>f.oninput=()=>{sample.value='';clearPrediction();});
byId('form').onsubmit=e=>{e.preventDefault();show();};
sample.value='139';
sample.onchange();
