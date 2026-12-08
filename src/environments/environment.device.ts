// Build para testar o APK no celular ligado por USB, com o Django rodando neste computador.
// O comando "adb reverse tcp:8000 tcp:8000" faz o localhost:8000 do celular apontar para o PC.
export const environment = {
  production: true,
  apiUrl: 'http://localhost:8000'
};
