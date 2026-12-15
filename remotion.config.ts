import { Config } from "@remotion/cli/config";

// WebGL headless: ANGLE (SwiftShader na CPU quando não há GPU). Testado na Fase 1.
Config.setChromiumOpenGlRenderer("angle");
Config.setVideoImageFormat("jpeg");
Config.setJpegQuality(92);
Config.setOverwriteOutput(true);
// Cenas 3D são pesadas na CPU: renderiza com metade dos núcleos por padrão.
Config.setConcurrency("50%");

// Navegador: por padrão o Remotion baixa o Chrome Headless Shell. Em redes restritas,
// aponte para um Chromium local: REMOTION_BROWSER_EXECUTABLE=/caminho/do/chrome-headless-shell
if (process.env.REMOTION_BROWSER_EXECUTABLE) {
  Config.setBrowserExecutable(process.env.REMOTION_BROWSER_EXECUTABLE);
}
