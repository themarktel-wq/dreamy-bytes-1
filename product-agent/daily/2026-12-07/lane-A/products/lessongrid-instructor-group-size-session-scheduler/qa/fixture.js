// Fixed fixture. 2026-07-03 is a Friday, 2026-07-04 a Saturday. Dates written out literally.
const wk=a=>[0,1,2,3,4,5,6].map(i=>a.includes(i));
const B=(id,c,p,paid)=>({id,customer:c,party:p,paid:!!paid,notes:''});
const S=(id,date,time,dur,level,max,min,instr,bookings,status)=>({id,date,time,dur,level,max,min,price:50,instr,bookings,status:status||'planned'});
module.exports={DATE:'2026-07-03',mk:()=>({S:{},waitlist:[],templates:[{id:'t1',name:'T',time:'09:00',dur:120,level:'Beginner',max:4,min:2,price:60}],
instructors:[{id:'A',name:'A',cert:'',maxHours:6,days:wk([1,2,3,4,5,6]),off:''},{id:'B',name:'B',cert:'',maxHours:4,days:wk([6,0]),off:''},{id:'C',name:'C',cert:'',maxHours:8,days:wk([0,1,2,3,4,5,6]),off:'2026-07-04'}],
sessions:[S('s1','2026-07-03','09:00',120,'Beginner',4,2,['A'],[B('b1','P1',3,true),B('b2','P2',2)]),S('s2','2026-07-03','10:00',90,'Improver',6,3,['A','B'],[B('b3','P3',2,true)]),S('s3','2026-07-03','13:00',120,'Beginner',4,2,['A'],[B('b4','P4',4,true)]),
S('s4','2026-07-03','15:00',120,'Advanced',3,2,['A'],[B('b5','P5',1)]),S('s5','2026-07-03','09:00',60,'Kids',5,2,[],[B('b6','P6',2)]),S('s8','2026-07-03','12:00',60,'Beginner',4,2,['A'],[B('b7','P7',2)],'weather'),
S('s6','2026-07-04','10:00',60,'Beginner',4,2,['C'],[]),S('s7','2026-07-04','14:00',120,'Beginner',4,2,['B'],[]),S('s9','2026-06-30','09:00',180,'Beginner',4,2,['C'],[]),S('s10','2026-07-05','10:00',120,'Beginner',4,2,['B'],[]),S('s11','2026-07-06','09:00',120,'Beginner',4,2,['A'],[])]})};
