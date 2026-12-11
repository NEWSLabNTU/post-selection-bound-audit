"""Read-only, local: parse CPER records dumped from WHEA-Logger events.  argv: file of 'time<TAB>hex' lines.  No system changes."""
import struct
import sys
import uuid

GUIDS = {
    '81212a96-09ed-4996-9471-8d729c8e69ed': 'Firmware Error Record Reference',
    '9876ccad-47b4-4bdb-b65e-16f193c4f3db': 'Processor Generic',
    'dc3ea0b0-a144-4797-b95b-53fa242b6e1d': 'IA32/X64 Processor',
    'a5bc1114-6f64-4ede-b863-3e83ed7c83b1': 'Memory Error',
    'd995e954-bbc1-430f-ad91-b44dcb3c6f35': 'PCI Express',
    'c5753963-3b84-4095-bf78-eddad3f9c9dd': 'PCI/PCI-X Bus',
    '8a1e1d01-42f9-4557-9c33-565e5cc3f7e8': 'WHEA X64/XPF MCA',
    '6f3380d1-6eb0-497f-a578-4d4c65a71617': 'WHEA Error Packet',
    'cf07c4bd-b789-4e18-b3c4-1f732cb57131': 'notify: BOOT (firmware boot error record)',
    'e8f56ffe-919c-4cc5-ba88-65abe14913bb': 'notify: MCE',
    'ae3fb8e6-7e20-4e3a-9b73-92de9b4e72ad': 'notify: CMC',
    '667dd791-c6b3-4c27-8a6b-0f8e722deb41': 'notify: NMI',
    '09a9d5ac-5204-4214-96e5-94992e752bcd': 'notify: PCIe',
}
SEV = {0: 'recoverable', 1: 'fatal', 2: 'corrected', 3: 'informational'}


def g(b):
    u = str(uuid.UUID(bytes_le=bytes(b)))
    return '%s (%s)' % (u, GUIDS.get(u, 'unknown'))


for line in open(sys.argv[1], encoding='utf-8-sig'):
    line = line.rstrip('\r\n')
    if not line.strip():
        continue
    when, hx = line.split('\t')
    d = bytes.fromhex(hx)
    print('=====', when, 'bytes', len(d), 'signature', d[:4])
    rev, end, count, sev, valid, length = struct.unpack_from('<HIHIII', d, 4)
    ts = d[24:32]
    print(' rev %#x sections %d severity %s valid %#x length %d' % (rev, count, SEV.get(sev, sev), valid, length))
    print(' timestamp %02x%02x-%02d-%02d %02d:%02d:%02d (flags %#x)' % (ts[7], ts[6], ts[5], ts[4], ts[2], ts[1], ts[0], ts[3]))
    print(' platform', g(d[32:48]))
    print(' partition', g(d[48:64]))
    print(' creator', g(d[64:80]))
    print(' notify', g(d[80:96]))
    rid, flags = struct.unpack_from('<QI', d, 96)
    print(' record_id %#x flags %#x' % (rid, flags))
    off = 128
    for i in range(count):
        s_off, s_len, s_rev, s_val, _res, s_flags = struct.unpack_from('<IIHBBI', d, off)
        s_type = d[off + 16:off + 32]
        fru = d[off + 32:off + 48]
        s_sev = struct.unpack_from('<I', d, off + 48)[0]
        text = d[off + 52:off + 72].split(b'\0')[0]
        print(' section %d off %d len %d flags %#x sev %s type %s fru_text %r' % (i, s_off, s_len, s_flags, SEV.get(s_sev, s_sev), g(s_type), text))
        body = d[s_off:s_off + s_len]
        name = GUIDS.get(str(uuid.UUID(bytes_le=bytes(s_type))), '')
        if name == 'Firmware Error Record Reference':
            print('   firmware record type', body[0], 'rev', body[1], 'record id', body[8:16].hex(), 'guid', g(body[16:32]) if len(body) >= 32 else None, 'data_len', len(body))
            printable = ''.join(chr(c) if 32 <= c < 127 else '.' for c in body[32:400])
            print('   ascii', printable[:360])
            print('   head hex', body[:96].hex())
        elif name == 'Processor Generic':
            v = struct.unpack_from('<Q', body, 0)[0]
            ptype, isa, err_type, oper, flgs, level = body[8], body[9], body[10], body[11], body[12], body[13]
            print('   valid %#x proc_type %d isa %d error_type %#x operation %d flags %#x level %d cpu_version %#x apic/proc_id %#x' % (
                v, ptype, isa, err_type, oper, flgs, level, struct.unpack_from('<Q', body, 16)[0], struct.unpack_from('<Q', body, 168)[0] if len(body) >= 176 else -1))
            print('   brand', body[24:152].split(b'\0')[0])
            print('   target %#x requester %#x responder %#x ip %#x' % tuple(struct.unpack_from('<Q', body, o)[0] for o in (176, 184, 192, 200)))
        elif name == 'IA32/X64 Processor':
            v, apic = struct.unpack_from('<QQ', body, 0)
            print('   valid %#x apic %#x cpuid %s' % (v, apic, body[16:64].hex()))
            n_err = (v >> 2) & 0x3f
            n_ctx = (v >> 8) & 0x3f
            print('   err_info %d ctx %d' % (n_err, n_ctx))
            o = 64
            for k in range(n_err):
                ig = g(body[o:o + 16])
                iv = struct.unpack_from('<Q', body, o + 16)[0]
                chk = struct.unpack_from('<Q', body, o + 24)[0]
                print('   info %d %s valid %#x check %#x target %#x requester %#x responder %#x ip %#x' % (
                    k, ig, iv, chk, *struct.unpack_from('<QQQQ', body, o + 32)))
                o += 64
        elif name == 'WHEA X64/XPF MCA':
            print('   head hex', body[:200].hex())
        elif name == 'Memory Error':
            print('   head hex', body[:80].hex())
        elif name == 'PCI Express':
            print('   port_type %d version %s command_status %s dev %s' % (struct.unpack_from('<I', body, 8)[0], body[12:16].hex(), body[16:24].hex(), body[24:40].hex()))
        elif name == 'WHEA Error Packet':
            print('   head hex', body[:160].hex())
        off += 72
