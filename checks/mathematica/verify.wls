(* Registers use an offset of one for Wolfram Language list indexing. *)
verify[program_String] := Module[{rows, n, v, counts, op, a, b, k, x, y, i},
 rows = Import[program, "Table"]; n = Length[rows];
 v = ConstantArray[0,n+1]; counts = ConstantArray[0,Max[rows[[All,4]]]];
 Do[
    {op,a,b,k} = rows[[i]];
    If[op==0, v[[i+1]]=a; Continue[]];
    x=v[[a+1]]; y=v[[b+1]];
    v[[i+1]]=Switch[op,1,x+y,2,x-y,3,x*y,4,If[y==0,Exit[2],x/y],
       5|6,If[!TrueQ[(x==y)===(op==5)], Print["failed case ",k]; Exit[1]];counts[[k]]++;0,
       _,Exit[2]],{i,n}];
 (* Terminate every row, including the last one, with a newline. *)
 Export["results/witness-mathematica.txt",
   StringJoin[MapIndexed[ToString[First[#2]]<>" "<>ToString[#1]<>"\n"&,counts]],"Text"];
];
verify["build/program.txt"];
