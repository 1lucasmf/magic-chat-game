const assert=require('node:assert/strict'), C=require('../core/magic-core.js');
assert.equal(C.total(C.parse('1 A\n99 Forest\n')),100);
assert.throws(()=>C.parse('bad'));
assert.deepEqual(C.diff([['A',1],['Forest',99]],[[' a ',1],['Forest',98],['B',1]]),{added:[['B',1]],removed:[['Forest',1]]});
assert.equal(C.tally([['Forest',1],['forest',2]]).get('forest').count,3);
assert.equal(C.ref({id:'cloud',version:'v1'}),'cloud@v1');
console.log('Magic Core: 5 assertions passed');
