# You're in a cave (TryHackMe)

> Writeup available in two languages / Writeup disponível em dois idiomas:
> [English](writeup/writeup-en.md) | [Português](writeup/writeup-pt-br.md)

| | |
|---|---|
| **Room** | [tryhackme.com/room/inacave](https://tryhackme.com/room/inacave) |
| **Difficulty / Dificuldade** | Insane |
| **Tags** | `docker` · `privesc` · `rpg` · `regex` |
| **Theme / Tema** | Text-based RPG / RPG baseado em texto |

## Read it / Leia

| Language / Idioma | File / Arquivo |
|---|---|
| 🇧🇷 Português | [`writeup/writeup-pt-br.md`](writeup/writeup-pt-br.md) |
| 🇬🇧 English | [`writeup/writeup-en.md`](writeup/writeup-en.md) |

Screenshots / Prints: [`images/`](images/)

Payload scripts / Scripts do payload: [`code/`](code/)

## About / Sobre

**EN:** A text-RPG style room. A TCP service on port 3333 takes "actions" as if it were a game, and that is where exploitation begins. The chain goes from arbitrary file read to root access on the host's disk. The writeup explains the reasoning behind each step, including what didn't work.

**PT:** Room no estilo RPG de texto. Um serviço TCP na porta 3333 recebe "ações" como se fosse um jogo, e é por ele que a exploração começa. A cadeia vai de leitura de arquivos até acesso de root ao disco do host. O writeup explica o raciocínio por trás de cada passo, incluindo o que não funcionou.

**Exploitation chain / Cadeia de exploração:**

```text
XXE  →  Java deserialization (RCE)  →  SSH brute force
     →  exposed GPG key  →  INVENTORY variable  →  writable start.sh + sudo kill  →  root in container
     →  privileged container, host disk mounted  →  root access to host disk
```

## Note on flags / Nota sobre as flags

**EN:** Flags, passwords and answers are redacted (`[REDACTED]`). The text still explains how to solve every step, so try the room first.

**PT:** Flags, senhas e respostas estão censuradas (`[REDACTED]`). Mesmo assim, o texto explica como resolver cada etapa, então tente a room antes de ler.

## Author / Autor

Daniel: [TryHackMe](https://tryhackme.com/p/Daniel8bit) · [GitHub](https://github.com/Daniel16Bit)
