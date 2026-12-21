/**
 * Escala da interface (legendas à parte): gráficos, carimbos, assinatura e transições foram
 * desenhados em px no 1080×1920. No vertical a escala é a largura/1080 (como sempre foi).
 * Na paisagem (vídeo longo) o quadro tem só 1080 de altura e é visto numa tela maior:
 * os elementos usam ~70% do tamanho, como se o quadro vertical tivesse 756 px de largura.
 */
export const LANDSCAPE_UI = 0.7;

export const uiScale = (width: number, height: number) => (height >= width ? width / 1080 : (height / 1080) * LANDSCAPE_UI);
