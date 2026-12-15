import collections, heapq

class BitWriter:
    def __init__(self): self.out=bytearray(); self.acc=0; self.n=0
    def put(self,value,count):
        for i in range(count-1,-1,-1):
            self.acc=(self.acc<<1)|((value>>i)&1); self.n+=1
            if self.n==8:
                self.out.append(self.acc); self.acc=0; self.n=0
    def finish(self):
        if self.n: self.out.append(self.acc<<(8-self.n))
        return bytes(self.out)

def huffman_lengths(freq, max_len=16):
    symbols=[s for s,f in enumerate(freq) if f]
    lengths=[0]*len(freq)
    if not symbols: return lengths
    if len(symbols)==1:
        lengths[symbols[0]]=1; return lengths
    heap=[]; counter=0
    for s in symbols:
        heapq.heappush(heap,(freq[s],counter,[s])); counter+=1
    depth={s:0 for s in symbols}
    while len(heap)>1:
        f1,_,g1=heapq.heappop(heap); f2,_,g2=heapq.heappop(heap)
        for s in g1+g2: depth[s]+=1
        heapq.heappush(heap,(f1+f2,counter,g1+g2)); counter+=1
    for s in symbols: lengths[s]=depth[s]
    # limit lengths: flatten overlong, then fix Kraft sum
    if max(lengths)>max_len:
        for s in symbols: lengths[s]=min(lengths[s],max_len)
        # Kraft in units of 2^-max_len
        while sum(1<<(max_len-lengths[s]) for s in symbols) > (1<<max_len):
            # lengthen the least frequent symbol that can grow
            cand=[s for s in symbols if lengths[s]<max_len]
            s=min(cand,key=lambda x:(freq[x],-lengths[x]))
            lengths[s]+=1
    return lengths

def canonical_codes(lengths):
    max_len=max(lengths) if lengths else 0
    counts=collections.Counter(l for l in lengths if l)
    code=0; next_code={}
    for length in range(1,max_len+1):
        next_code[length]=code
        code=(code+counts.get(length,0))<<1
    codes={}
    for symbol,length in enumerate(lengths):
        if length:
            codes[symbol]=(next_code[length],length)
            next_code[length]+=1
    return codes

def lz77(data):
    """Greedy hash-chain LZ77. Returns list of (symbol, dist) where
    symbol<256 literal, else match length=symbol-256+3, dist is
    decoder distance (match_start = pos-dist-1)."""
    n=len(data); out=[]; pos=0
    table={}
    def insert(p):
        if p+2<n:
            key=data[p:p+3]
            table.setdefault(key,[]).append(p)
    while pos<n:
        best_len=0; best_dist=0
        if pos+2<n:
            cands=table.get(data[pos:pos+3],[])
            for cand in reversed(cands[-32:]):
                dist=pos-cand-1
                if dist>=8192: break
                length=0
                while pos+length<n and length<256 and data[cand+length]==data[pos+length]:
                    length+=1
                if length>best_len:
                    best_len=length; best_dist=dist
                    if length>=256: break
        if best_len>=3:
            out.append((256+best_len-3,best_dist))
            for p in range(pos,pos+best_len): insert(p)
            pos+=best_len
        else:
            out.append((data[pos],0))
            insert(pos); pos+=1
    return out

def pos_class(dist):
    if dist==0: return 0,0,0
    p=dist.bit_length()
    return p, dist-(1<<(p-1)), p-1

def encode_c_lengths(w,lengths,t_codes):
    # trim trailing zeros: n = last nonzero index+1
    n=len(lengths)
    while n>0 and lengths[n-1]==0: n-=1
    if n==0:
        w.put(0,9); w.put(0,9); return
    w.put(n,9)
    i=0
    while i<n:
        if lengths[i]==0:
            run=0
            while i+run<n and lengths[i+run]==0: run+=1
            while run>0:
                if run>=20:
                    take=min(run,20+511)
                    code,l=t_codes[2]; w.put(code,l); w.put(take-20,9)
                    run-=take; i+=take
                elif run>=3:
                    code,l=t_codes[1]; w.put(code,l); w.put(run-3,4)
                    i+=run; run=0
                else:
                    code,l=t_codes[0]; w.put(code,l)
                    i+=1; run-=1
        else:
            code,l=t_codes[lengths[i]+2]; w.put(code,l); i+=1

def t_symbol_freq(lengths):
    freq=[0]*19; n=len(lengths)
    while n>0 and lengths[n-1]==0: n-=1
    i=0
    while i<n:
        if lengths[i]==0:
            run=0
            while i+run<n and lengths[i+run]==0: run+=1
            while run>0:
                if run>=20:
                    take=min(run,531); freq[2]+=1; run-=take; i+=take
                elif run>=3:
                    freq[1]+=1; i+=run; run=0
                else:
                    freq[0]+=1; i+=1; run-=1
        else:
            freq[lengths[i]+2]+=1; i+=1
    return freq

def write_pt_table(w,lengths,nbit,special):
    n=len(lengths)
    while n>0 and lengths[n-1]==0: n-=1
    if n==0:
        w.put(0,nbit); w.put(0,nbit); return
    w.put(n,nbit)
    i=0
    while i<n:
        c=lengths[i]
        if c<7:
            w.put(c,3)
        else:
            w.put(7,3)
            for _ in range(c-7): w.put(1,1)
            w.put(0,1)
        i+=1
        if i==special:
            # skip zero lengths
            skip=0
            while i+skip<n and lengths[i+skip]==0 and skip<3: skip+=1
            w.put(skip,2); i+=skip

def lh5_encode(data, block_symbols=16384):
    symbols=lz77(data)
    w=BitWriter()
    for start in range(0,len(symbols),block_symbols):
        block=symbols[start:start+block_symbols]
        c_freq=[0]*510; p_freq=[0]*14
        for sym,dist in block:
            c_freq[sym]+=1
            if sym>=256:
                p,_,_=pos_class(dist); p_freq[p]+=1
        c_lengths=huffman_lengths(c_freq)
        p_lengths=huffman_lengths(p_freq)
        t_freq=t_symbol_freq(c_lengths)
        t_lengths=huffman_lengths(t_freq)
        t_codes=canonical_codes(t_lengths)
        c_codes=canonical_codes(c_lengths)
        p_codes=canonical_codes(p_lengths)
        w.put(len(block),16)
        write_pt_table(w,t_lengths,5,3)
        encode_c_lengths(w,c_lengths,t_codes)
        write_pt_table(w,p_lengths,4,-1)
        for sym,dist in block:
            code,l=c_codes[sym]; w.put(code,l)
            if sym>=256:
                p,extra,ebits=pos_class(dist)
                code,l=p_codes[p]; w.put(code,l)
                if ebits: w.put(extra,ebits)
    return w.finish()
