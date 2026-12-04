def compress(raw):
 n=len(raw);cost=[999999]*(n+1);cost[n]=0;ops=[None]*n
 for i in range(n-1,-1,-1):
  def offer(k,cmd):
   v=len(cmd)+cost[i+k]
   if v<cost[i]:cost[i]=v;ops[i]=(k,bytes(cmd))
  for k in range(1,min(64,n-i)+1):offer(k,bytes([k-1])+raw[i:i+k])
  for k in range(3,min(4098,n-i)+1):
   if raw[i+k-1]!=raw[i] or raw[i+k-2]!=raw[i]:break
   offer(k,bytes([0xf0+k-3,raw[i]]) if k<=10 else (0xe000+k-3).to_bytes(2,'big')+bytes([raw[i]]))
  for j in range(i-1,max(-1,i-32767),-1):
   if raw[j]!=raw[i]:continue
   k=1
   while k<65 and i+k<n and raw[j+k]==raw[i+k]:k+=1
   for l in range(2,k+1):
    d=i-j
    if d<=1023 and l<=17:offer(l,(0x8000|((l-2)<<10)|d).to_bytes(2,'big'))
    else:offer(l,(0xc00000|((l-2)<<15)|d).to_bytes(3,'big'))
  for k in range(1,min(16,(n-i)//2)+1):
   if raw[i+2*k-2]!=raw[i+2*k-1]:break
   offer(k*2,bytes([0x50+k-1])+raw[i:i+2*k:2])
  for parity in (0,1):
   for k in range(2,min(17,(n-i)//2)+1):
    if any(raw[i+2*j+parity]!=raw[i+parity] for j in range(k)):break
    offer(k*2,bytes([(0x60 if parity==0 else 0x70)+k-2,raw[i+parity]])+raw[i+1-parity:i+2*k:2])
 out=bytearray();i=0
 while i<n:k,cmd=ops[i];out.extend(cmd);i+=k
 out.append(255);return out
