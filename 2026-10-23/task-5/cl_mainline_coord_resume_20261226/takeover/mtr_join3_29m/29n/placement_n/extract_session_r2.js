(ts)=>(ts[0]?.output?.text?.trim().split(/\r?\n/).filter(z=>/^COPIED prod_[a-z]+_s0[67] shards 2915 kept 0 bytes 457[0-9]+$/.test(z))||[])
