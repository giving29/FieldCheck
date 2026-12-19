// Syntax-check every inline <script> in the given HTML files.
const fs=require('fs');let bad=0;
for(const f of process.argv.slice(2)){const s=fs.readFileSync(f,'utf8');const re=/<script(?![^>]*\bsrc=)(?![^>]*type="(?:application\/ld\+json|text\/template)")[^>]*>([\s\S]*?)<\/script>/g;let m;
 while((m=re.exec(s))){try{new Function(m[1])}catch(e){bad++;console.log('BAD',f,e.message)}}}
console.log(bad?bad+' bad':'all inline scripts parse');process.exit(bad?1:0);
