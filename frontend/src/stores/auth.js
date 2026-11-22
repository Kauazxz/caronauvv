import { computed, reactive } from 'vue'

// ==========================================================
// Estado de login compartilhado entre as telas.
// O token fica no localStorage para o usuario continuar logado
// ao recarregar a pagina (o logout so descarta o token).
// ==========================================================
const CHAVE = 'caronauvv.sessao'

function lerSessao() {
  try {
    return JSON.parse(localStorage.getItem(CHAVE)) || {}
  } catch {
    return {}
  }
}

const salvo = lerSessao()

export const auth = reactive({
  token: salvo.token || null,
  usuario: salvo.usuario || null
})

export const logado = computed(() => Boolean(auth.token))

function persistir() {
  try {
    if (auth.token) {
      localStorage.setItem(CHAVE, JSON.stringify({ token: auth.token, usuario: auth.usuario }))
    } else {
      localStorage.removeItem(CHAVE)
    }
  } catch {
    /* navegador sem localStorage: a sessao dura so ate fechar a aba */
  }
}

export function entrar(token, usuario) {
  auth.token = token
  auth.usuario = usuario
  persistir()
}

export function atualizarUsuario(usuario) {
  auth.usuario = usuario
  persistir()
}

export function sair() {
  auth.token = null
  auth.usuario = null
  persistir()
}
