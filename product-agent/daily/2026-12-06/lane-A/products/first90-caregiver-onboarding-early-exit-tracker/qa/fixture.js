// Fixed fixture (today = 2026-06-30). Dates written out literally, not computed.
module.exports={TODAY:'2026-06-30',D:{S:{agency:'Test Agency',stall:3,noc:14,early:90,ps:'2026-04-01',pe:'2026-06-30',rec:1200,trn:800,ot:300,tpl:{}},
milestones:[{id:'m1',name:'Paperwork',days:2},{id:'m2',name:'Orientation',days:5},{id:'m3',name:'Check-in day 30',days:30}],
caregivers:[
{id:'c1',name:'C1',phone:'1',start:'2026-06-28',status:'active',end:'',done:{},contacts:[]},
{id:'c2',name:'C2',phone:'2',start:'2026-06-20',status:'active',end:'',done:{},contacts:[{date:'2026-06-25',note:''}]},
{id:'c3',name:'C3',phone:'3',start:'2026-06-20',status:'active',end:'',done:{m1:'2026-06-21',m2:'2026-06-26'},contacts:[{date:'2026-06-28',note:''}]},
{id:'c4',name:'C4',phone:'4',start:'2026-06-10',status:'active',end:'',done:{m1:'2026-06-11'},contacts:[{date:'2026-06-10',note:''}]},
{id:'c5',name:'C5',phone:'5',start:'2026-03-01',status:'active',end:'',done:{m1:'2026-03-02',m2:'2026-03-05'},contacts:[]},
{id:'c6',name:'C6',phone:'6',start:'2026-03-01',status:'active',end:'',done:{m1:'2026-03-02',m2:'2026-03-05',m3:'2026-03-31'},contacts:[{date:'2026-06-25',note:''}]},
{id:'c7',name:'C7',phone:'7',start:'2026-06-27',status:'active',end:'',done:{},contacts:[]},
{id:'c8',name:'C8',phone:'8',start:'2026-03-01',status:'separated',end:'2026-03-15',done:{},contacts:[]},
{id:'c9',name:'C9',phone:'9',start:'2026-04-01',status:'separated',end:'2026-04-04',done:{},contacts:[]},
{id:'c10',name:'C10',phone:'10',start:'2026-04-10',status:'separated',end:'2026-05-20',done:{},contacts:[]},
{id:'c11',name:'C11',phone:'11',start:'2026-01-10',status:'separated',end:'2026-06-10',done:{},contacts:[]},
{id:'c12',name:'C12',phone:'12',start:'2026-06-01',status:'separated',end:'2026-06-08',done:{},contacts:[]}]}};
