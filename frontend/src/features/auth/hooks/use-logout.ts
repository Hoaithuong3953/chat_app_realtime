import { useAuthStore } from '@/features/auth/auth.store'
import { notify } from '@/utils/notify'
import { useTranslation } from 'react-i18next'

export function useLogout() {
  const clearAuth = useAuthStore(
    (state) => state.clearAuth,
  )

  const {t} = useTranslation('auth/logout')

  const logout = () => {
    clearAuth()

    notify.success({message: t('success')})
  }

  return logout
}