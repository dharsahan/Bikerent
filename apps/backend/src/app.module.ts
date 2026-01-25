import { Module } from '@nestjs/common';
import { TypeOrmModule } from '@nestjs/typeorm';
import { AppController } from './app.controller';
import { AppService } from './app.service';
import { User } from './users/user.entity';
import { Vehicle } from './vehicles/vehicle.entity';

@Module({
  imports: [
    TypeOrmModule.forRoot({
      type: 'postgres',
      host: 'localhost',
      port: 5432,
      username: 'admin',
      password: 'password',
      database: 'p2p_core',
      entities: [User, Vehicle],
      synchronize: true, // Only for development/scaffolding
    }),
    TypeOrmModule.forFeature([User, Vehicle]),
  ],
  controllers: [AppController],
  providers: [AppService],
})
export class AppModule {}
