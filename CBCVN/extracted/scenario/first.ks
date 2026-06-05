[image storage="monitor.jpg" layer=base page=fore]

[iscript]
tf.username = "";
tf.password = "";
tf.result   = false;
[endscript]
a
[resetfont]
[font color=0x00FF41 size=16 face="Courier New"]
[cm]
> SYSTEM BOOT...[r]
> CBC SECURE TERMINAL v1.0[r]
> ──────────────────────────────[r]
[l][r]
> You stumble upon an unknown PC left unattended.[r]
> A login prompt stares back at you.[r]
[l][r]
> LOGIN REQUIRED[r]
> Enter credentials to continue.[r]
[p]

[cm]
[font color=0x00FF41 size=16 face="Courier New"]
> Username :[r]
[edit name=tf.username width=380 height=22 maxlength=32][r]
[r]
[link target=*confirm_user][font color=0xFFFFFF]>> Confirm[resetfont][endlink]
   [link target=*abort][font color=0x888888]>> Cancel[resetfont][endlink][r]
[s]

*confirm_user
[commit]

[cm]
[font color=0x00FF41 size=16 face="Courier New"]
> Username : [emb exp="tf.username"][r]
> Password :[r]
[edit name=tf.password width=380 height=22 maxlength=64 password=true][r]
[r]
[link target=*confirm_pass][font color=0xFFFFFF]>> Confirm[resetfont][endlink]
   [link target=*abort][font color=0x888888]>> Cancel[resetfont][endlink][r]
[s]

*confirm_pass
[commit]

[iscript]
tf.result = global.IIII("" + tf.username, "" + tf.password);
[endscript]

[if exp="tf.result"]
[jump target=*good_end]
[endif]

; ── bad end ──────────────────────────────────────────────────────────────────
[cm]
[font color=0xFF4444 size=16 face="Courier New"]
> ACCESS DENIED[r]
> Invalid credentials.[r]
[l][r]
> SYSTEM LOCKOUT. CONNECTION TERMINATED.[r]
[l]
[s]

*abort
[cm]
[font color=0x888888 size=16 face="Courier New"]
> CONNECTION TERMINATED.[r]
[l]
[s]

*good_end

[cm]
[font color=0x00FF41 size=16 face="Courier New"]
> ACCESS GRANTED.[r]
> Welcome back.[r]
[l][r]
> Decrypting partitions...[r]
[l][r]
[p]

[iscript]
var _creds = ("" + tf.username) + ("" + tf.password);
var _key = [];
var _ki;
for (_ki = 0; _ki < 16; _ki++) _key[_ki] = #_creds[_ki];

var _dec = global.cipher(
    _key,
    [0,0,0,0, 0,0,0,0, 0,0,0,0, 0,0,0,0],
    global._FLAG_ENC
);

var _fw = global._FLAG_W;
var _fh = global._FLAG_H;

kag.fore.base.fillRect(0, 0, 640, 480, 0x0D1117);

var _tileX = int(560 / _fw);
var _tileY = int(360 / _fh);
var _tile  = (_tileX < _tileY) ? _tileX : _tileY;
if (_tile < 1) _tile = 1;

var _ox = (640 - _fw * _tile) >> 1;
var _oy = 80 + ((360 - _fh * _tile) >> 1);

var _bidx = 0;
var _bx, _by, _r, _g, _b, _col;
for (_by = 0; _by < _fh; _by++) {
    for (_bx = 0; _bx < _fw; _bx++) {
        _r = _dec[_bidx];
        _g = _dec[_bidx + 1];
        _b = _dec[_bidx + 2];
        _bidx += 3;
        _col = _r * 65536 + _g * 256 + _b;
        kag.fore.base.fillRect(
            _ox + _bx * _tile,
            _oy + _by * _tile,
            _tile, _tile, _col
        );
    }
}
[endscript]

[cm]
[font color=0x00FF41 size=14 face="Courier New"]
> Flag decrypted. Submit the flag above.[r]
[l]
[s]
