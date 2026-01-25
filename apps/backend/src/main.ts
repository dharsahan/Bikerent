import { NestFactory } from '@nestjs/core';
import { AppModule } from './app.module';

async function bootstrap() {
  const app = await NestFactory.create(AppModule);
  // Using port 4000 to avoid conflict with Next.js (3000)
  await app.listen(process.env.PORT ?? 4000);
}
bootstrap();
